import pandas as pd

class Detector:
    """
    The Detector class identifies 'broken' patterns in the marketing data.
    It is designed to find waste, measurement gaps, and engagement issues.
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
        Rule 1: Terms containing 'junk' keywords (e.g., 'free', 'jobs').
        Rule 2: High-cost terms with zero conversions.
        """
        junk_list = self.config.get('junk_keywords', [])
        cost_threshold = self.config.get('thresholds', {}).get('search_term_cost_threshold', 100)

        # 1. Find terms containing junk keywords
        # We create a regex pattern from the junk list
        pattern = '|'.join([f"\\b{word}\\b" for word in junk_list])
        junk_mask = search_terms_df['Search Term'].str.contains(pattern, case=False, na=False)
        junk_terms = search_terms_df[junk_mask].copy()
        junk_terms['issue_type'] = 'Junk Keyword'

        # 2. Find high-cost terms with zero conversions
        # We define 'waste' as a term that has spent > threshold but has 0 platform conversions
        waste_mask = (search_terms_df['Cost ($)'] > cost_threshold) & (search_terms_df['Platform Conversions'] == 0)
        waste_terms = search_terms_df[waste_mask].copy()
        waste_terms['issue_type'] = 'High Cost / Zero Conversion'

        # Combine findings
        combined = pd.concat([junk_terms, waste_terms]).drop_duplicates(subset=['Search Term'])

        if not combined.empty:
            self.results.append({
                'type': 'Search Waste',
                'count': len(combined),
                'data': combined[['Search Term', 'Cost ($)', 'Platform Conversions', 'issue_type']]
            })

        return combined

    def detect_conversion_gaps(self, reconciliation_df):
        """
        Finds significant discrepancies between Platform Conversions and CRM Leads.
        """
        # The threshold is a percentage (e.g., 0.15 for 15%)
        gap_pct_threshold = self.config.get('thresholds', {}).get('conversion_gap_percent', 15) / 100

        # We calculate the gap as a percentage of the reported platform conversions
        # to avoid dividing by zero.
        reconciliation_df['gap_pct'] = (reconciliation_df['Conv Gap'] / reconciliation_df['Platform Conversions']).replace([float('inf'), -float('inf')], 0).fillna(0)

        gap_rows = reconciliation_df[reconciliation_df['gap_pct'] > gap_pct_threshold]

        if not gap_rows.empty:
            self.results.append({
                'type': 'Conversion Gap',
                'count': len(gap_rows),
                'data': gap_rows[['Month', 'Campaign', 'Platform Conversions', 'Leads', 'Conv Gap']]
            })

        return gap_rows

    def detect_engagement_decay(self, website_engagement_df, median_time):
        """
        Flags campaigns with suspiciously low session duration.
        """
        # We look for campaigns where the average engaged time is significantly lower than the median
        # We'll use a 'warning' threshold: half of the median time.
        warning_threshold = median_time * 0.5

        low_engagement = website_engagement_df[website_engagement_df['Avg Engaged Time (sec)'] < warning_threshold]

        if not low_engagement.empty:
            self.results.append({
                'type': 'Low Engagement',
                'count': len(low_engagement),
                'data': low_engagement[['Campaign', 'Avg Engaged Time (sec)', 'Sessions']]
            })

        return low_engagement
