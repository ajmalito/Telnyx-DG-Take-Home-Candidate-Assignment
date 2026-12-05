import pandas as pd
import yaml
import os
from src.detector import Detector
from src.grower import Grower

class Orchestrator:
    def __init__(self, data_path, config_path, output_dir):
        self.data_path = data_path
        self.output_dir = output_dir

        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        self.detector = Detector(self.config)
        self.grower = Grower(self.config)

        # Data storage
        self.data = {}
        self.analysis_results = {}

    def load_data(self):
        """Loads all required sheets from the Excel dataset."""
        print(f"--- Loading Data from {self.data_path} ---")
        xl = pd.ExcelFile(self.data_path)

        # Load all sheets
        for sheet in xl.sheet_names:
            self.data[sheet] = xl.parse(sheet)

        print(f"Loaded sheets: {list(self.data.keys())}")

    def run_analysis(self):
        """Executes the full detection and growth workflow."""
        print("--- Running Analysis ---")

        # 1. Run Detection
        # Search Waste
        self.analysis_results['search_waste'] = self.detector.detect_search_waste(self.data['Search Terms (last 90d)'])

        # Conversion Gaps
        reconciliation = self._compute_reconciliation()
        self.analysis_results['conversion_gaps'] = self.detector.detect_conversion_gaps(reconciliation)

        # Engagement Decay
        median_time = self.data['Website Engagement']['Avg Engaged Time (sec)'].median()
        self.analysis_results['engagement_issues'] = self.detector.detect_engagement_decay(self.data['Website Engagement'], median_time)

        # 2. Run Growth
        self.analysis_results['winners'] = self.grower.identify_winners(self.data['Search Terms (last 90d)'])
        self.analysis_results['suggestions'] = self.grower.generate_keyword_suggestions(self.analysis_results['winners'])

        print("Analysis Complete.")

    def _compute_reconciliation(self):
        """
        Internal helper to reconcile Platform vs CRM data for the Detector.
        """
        platform = self.data['Platform Performance']
        crm = self.data['CRM Funnel']

        # Normalize date columns
        platform['Month'] = pd.to_datetime(platform['Month'], format='%b %Y')
        crm['Lead Created Month'] = pd.to_datetime(crm['Lead Created Month'], format='%b %Y')

        # Aggregate Platform Spend/Conversions
        platform_agg = platform.groupby(['Month', 'Campaign', 'Channel', 'Product', 'Objective']).agg({
            'Spend ($)': 'sum',
            'Platform Conversions': 'sum'
        }).reset_index()

        # Aggregate CRM Leads/MQLs
        crm_agg = crm.groupby(['Lead Created Month', 'Campaign (last touch)', 'Channel', 'Product']).agg({
            'Leads': 'sum'
        }).reset_index()

        # Merge
        recon = pd.merge(
            platform_agg,
            crm_agg,
            left_on=['Month', 'Campaign', 'Channel', 'Product'],
            right_on=['Lead Created Month', 'Campaign (last touch)', 'Channel', 'Product'],
            how='outer'
        ).fillna(0)

        # Create the 'Conv Gap' column required by the Detector
        recon['Conv Gap'] = recon['Platform Conversions'] - recon['Leads']

        return recon

    def save_results(self):
        """Writes all findings to the output directory."""
        print(f"--- Saving Results to {self.output_dir} ---")

        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

        # 1. Save CSVs
        self.analysis_results['search_waste'].to_csv(f"{self.output_dir}/proposed_changes.csv", index=False)
        self.analysis_results['suggestions'].to_csv(f"{self.output_dir}/suggested_keywords.csv", index=False)

        # 2. Save Summary Markdown
        with open(f"{self.output_dir}/summary.md", "w") as f:
            f.write("# Demand Gen Engine: Executive Summary\n\n")
            f.write("## 🚨 Remediation Required\n")

            for issue_type, result in [
                ("Search Waste", self.analysis_results['search_waste']),
                ("Conversion Gaps", self.analysis_results['conversion_gaps']),
                ("Engagement Issues", self.analysis_results['engagement_issues'])
            ]:
                if not result.empty:
                    f.write(f"### {issue_type}\n")
                    f.write(f"Detected **{len(result)}** issues. See `proposed_changes.csv` for details.\n\n")
                else:
                    f.write(f"### {issue_type}\nNo critical issues detected.\n\n")

            f.write("## 📈 Growth Opportunities\n")
            if not self.analysis_results['winners'].empty:
                f.write(f"Found **{len(self.analysis_results['winners'])}** high-performing search terms.\n")
                f.write("See `suggested_keywords.csv` for the expansion list.\n")
            else:
                f.write("No significant growth patterns identified in the current dataset.\n")

        print("Results saved successfully.")
