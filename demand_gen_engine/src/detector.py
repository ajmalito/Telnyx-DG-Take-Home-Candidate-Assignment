import pandas as pd

class Detector:
    """
    The Detector class identifies 'broken' patterns in the marketing data.
    It is designed to find waste, measurement gaps, and engagement issues,
    providing both raw data and strategic reasoning.
    """

    def __init__(self, config):
        """
        Initialize with the project configuration.
        :param config: A dictionary containing thresholds and keyword lists.
        """
        self.config = config
        self.results = []

    def detect_search_waste(self, search_terms_df):
        """
        Finds search terms that are likely wasting budget.
        Returns a tuple of (suppression_list, removal_list, findings)
        """
        suppression_list = []
        removal_list = []
        findings = []

        # 1. Find terms containing junk keywords (for the Suppression List)
        junk_list = self.config.get('suppression_keywords', [])
        pattern = '|'.join([f"\\b{word}\\b" for word in junk_list])
        junk_mask = search_terms_df['Search Term'].str.contains(pattern, case=False, na=False)
        junk_terms = search_terms_df[junk_mask].copy()

        if not junk_terms.empty:
            suppression_list = junk_terms['Search Term'].unique().tolist()
            findings.append({
                'type': 'Search Waste (Intent Mismatch)',
                'reasoning': f"Found {len(suppression_list)} terms containing low-intent keywords (e.g., {', '.join(junk_list[:3])}). These terms attract consumers/job-seekers rather than buyers.",
                'impact': 'High'
            })

        # 2. Find high-cost/zero-conversion terms (for the Removal List)
        cost_threshold = self.config.get('thresholds', {}).get('search_term_cost_threshold', 100)
        waste_mask = (search_terms_df['Cost ($)'] > cost_threshold) & (search_terms_df['Platform Conversions'] == 0)
        waste_terms = search_terms_df[waste_mask].copy()

        if not waste_terms.empty:
            # If a campaign has a high concentration of these, suggest removing the campaign/channel
            # For simplicity, we'll suggest the specific search terms for suppression first
            # But if the spend is massive, we flag the campaign for removal.
            removal_list = waste_terms['Campaign'].unique().tolist()
            findings.append({
                'type': 'Wasteful Campaigns',
                'reasoning': f"The following campaigns have high spend but zero conversions: {', '.join(removal_list[:3])}. These should be reviewed for immediate pausing.",
                'impact': 'Critical'
            })

        return suppression_list, removal_list, findings

    def detect_conversion_gaps(self, reconciliation_df):
        """
        Finds significant discrepancies between Platform Conversions and CRM Leads.
        """
        gap_pct_threshold = self.config.get('thresholds', {}).get('conversion_gap_percent', 15) / 100
        reconciliation_df['gap_pct'] = (reconciliation_df['Conv Gap'] / reconciliation_df['Platform Conversions']).replace([float('inf'), -float('inf')], 0).fillna(0)
        gap_rows = reconciliation_df[reconciliation_df['gap_pct'] > gap_pct_threshold]

        if not gap_rows.empty:
            findings = [{
                'type': 'Conversion Reporting Gap',
                'reasoning': f"Significant mismatch detected between platform conversions and CRM leads. This suggests 'soft' conversions are inflating reported performance.",
                'impact': 'High'
            }]
            return gap_rows, findings

        return pd.DataFrame(), []

    def detect_engagement_decay(self, website_engagement_df, median_time):
        """
        Flags campaigns with suspiciously low session duration.
        """
        warning_threshold = median_time * 0.5
        low_engagement = website_engagement_df[website_engagement_df['Avg Engaged Time (sec)'] < warning_threshold]

        if not low_engagement.empty:
            findings = [{
                'type': 'Traffic Quality Alert',
                'reasoning': f"Campaigns identified with average session durations significantly below the median ({median_time:.1f}s). This indicates low-quality traffic or landing page friction.",
                'impact': 'Medium'
            }]
            return low_engagement, findings

        return pd.DataFrame(), []
