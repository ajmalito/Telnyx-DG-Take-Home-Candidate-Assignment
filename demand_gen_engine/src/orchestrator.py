import os
import yaml
import pandas as pd
from datetime import datetime
from src.detector import Detector
from src.grower import Grower
from src.visualizer import Visualizer

class Orchestrator:
    def __init__(self, data_path, config_path, output_dir):
        self.data_path = data_path
        self.config_path = config_path
        self.base_output_dir = output_dir

        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        self.detector = Detector(self.config)
        self.grower = Grower(self.config)
        self.data = {}
        self.analysis_results = {}

    def load_data(self):
        print(f"--- Loading Data from {self.data_path} ---")
        import pandas as pd
        xl = pd.ExcelFile(self.data_path)
        for sheet in xl.sheet_names:
            self.data[sheet] = xl.parse(sheet)
        print(f"Loaded sheets: {list(self.data.keys())}")

    def run_analysis(self):
        print("--- Running Analysis ---")

        # 1. Detection
        suppress, remove, s_findings = self.detector.detect_search_waste(self.data['Search Terms (last 90d)'])
        self.analysis_results['suppression_list'] = suppress
        self.analysis_results['removal_list'] = remove
        self.analysis_results['search_waste_findings'] = s_findings

        recon = self._compute_reconciliation()
        gap_df, gap_findings = self.detector.detect_conversion_gaps(recon)
        self.analysis_results['conversion_gap_df'] = gap_df
        self.analysis_results['conversion_gap_findings'] = gap_findings

        median_time = self.data['Website Engagement']['Avg Engaged Time (sec)'].median()
        eng_df, eng_findings = self.detector.detect_engagement_decay(self.data['Website Engagement'], median_time)
        self.analysis_results['engagement_findings'] = eng_findings

        # 2. Growth
        self.analysis_results['winners'] = self.grower.identify_winners(self.data['Search Terms (last 90d)'])
        self.analysis_results['suggestions'] = self.grower.generate_keyword_suggestions(self.analysis_results['winners'])
        print("Analysis Complete.")

    def _compute_reconciliation(self):
        platform = self.data['Platform Performance']
        crm = self.data['CRM Funnel']
        platform['Month'] = pd.to_datetime(platform['Month'], format='%b %Y')
        crm['Lead Created Month'] = pd.to_datetime(crm['Lead Created Month'], format='%b %Y')

        platform_agg = platform.groupby(['Month', 'Campaign', 'Channel', 'Product', 'Objective']).agg({
            'Spend ($)': 'sum', 'Platform Conversions': 'sum'
        }).reset_index()

        crm_agg = crm.groupby(['Lead Created Month', 'Campaign (last touch)', 'Channel', 'Product']).agg({
            'Leads': 'sum'
        }).reset_index()

        recon = pd.merge(
            platform_agg, crm_agg,
            left_on=['Month', 'Campaign', 'Channel', 'Product'],
            right_on=['Lead Created Month', 'Campaign (last touch)', 'Channel', 'Product'],
            how='outer'
        ).fillna(0)
        recon['Conv Gap'] = recon['Platform Conversions'] - recon['Leads']
        return recon

    def save_results(self):
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        dataset_name = os.path.basename(self.data_path).split('.')[0]
        run_dir = os.path.join(self.base_output_dir, f"{dataset_name}_{timestamp}")

        if not os.path.exists(run_dir):
            os.makedirs(run_dir)

        print(f"--- Saving Results to {run_dir} ---")

        # 1. Save Suppression & Removal lists
        pd.DataFrame(self.analysis_results['suppression_list'], columns=['Keyword']).to_csv(f"{run_dir}/suppression_list.csv", index=False)
        pd.DataFrame(self.analysis_results['removal_list'], columns=['Campaign']).to_csv(f"{run_dir}/removal_list.csv", index=False)

        # 2. Save Growth suggestions
        self.analysis_results['suggestions'].to_csv(f"{run_dir}/suggested_keywords.csv", index=False)

        # 3. Save Narrative Summary
        self._generate_narrative_summary(run_dir)

        # 4. Run Visualizer
        visualizer = Visualizer(run_dir)
        visualizer.create_dashboard(self.analysis_results, self.data_path)
        print(f"✅ All files saved to {run_dir}")

    def _generate_narrative_summary(self, run_dir):
        with open(f"{run_dir}/summary.md", "w") as f:
            f.write("# Demand Gen Engine: Executive Briefing\n\n")
            f.write(f"**Run Timestamp**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"**Source Dataset**: `{os.path.basename(self.data_path)}`\n\n")

            f.write("## 🚨 Critical Issues & Remediation\n")
            all_findings = (
                self.analysis_results['search_waste_findings'] +
                self.analysis_results['conversion_gap_findings'] +
                self.analysis_results['engagement_findings']
            )

            if not all_findings:
                f.write("No critical issues detected in this run. The program appears healthy.\n")
            else:
                for finding in all_findings:
                    f.write(f"### {finding['type']} ({finding['impact']})\n")
                    f.write(f"**Analysis**: {finding['reasoning']}\n\n")

            f.write("## 📈 Growth & Expansion\n")
            if not self.analysis_results['winners'].empty:
                f.write(f"We identified **{len(self.analysis_results['winners'])}** high-performing search terms. "
                        "These should be used as the foundation for your next keyword expansion cycle.\n\n")
                f.write("### Top Performing Terms\n")
                f.write(self.analysis_results['winners'][['Search Term', 'efficiency_score']].to_markdown(index=False))
            else:
                f.write("No clear growth patterns identified in this run. Focus on stabilizing existing channels.\n")

            f.write("\n\n---\n*This report was automatically generated by the Demand Gen Engine.*")
