import os
import glob
import yaml
from datetime import datetime
from src.orchestrator import Orchestrator
from src.visualizer import Visualizer

class DataIngestor:
    def __init__(self, base_dir):
        self.base_dir = base_dir
        self.data_dir = os.path.join(base_dir, 'data')
        self.output_dir = os.path.join(base_dir, 'output')
        self.tracker_path = os.path.join(base_dir, 'PROCESSED_DATASETS.md')
        self.config_path = os.path.join(base_dir, 'config.yaml')

    def get_processed_files(self):
        """Reads the tracker file and returns a set of filenames."""
        if not os.path.exists(self.tracker_path):
            return set()

        with open(self.tracker_path, 'r') as f:
            content = f.read()
            import re
            return set(re.findall(r'\[(.*?)\]\(.*?\)', content))

    def mark_as_processed(self, filename):
        """Appends a new entry to the tracker file."""
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.tracker_path, 'a') as f:
            f.write(f"- [{filename}]({filename}) — Processed on {date_str}\n")

    def run_batch(self):
        """Scans the data directory and processes any new files."""
        processed_files = self.get_processed_files()
        all_files = glob.glob(os.path.join(self.data_dir, "*.xlsx")) + \
                    glob.glob(os.path.join(self.data_dir, "*.csv"))

        if not all_files:
            print("No data files found in /data.")
            return

        new_files = [f for f in all_files if os.path.basename(f) not in processed_files]

        if not new_files:
            print("No new files to process.")
            return

        print(f"Found {len(new_files)} new files. Starting batch process...")

        for file_path in new_files:
            filename = os.path.basename(file_path)
            print(f"\n>>> Processing: {filename}")

            # Create a sub-directory for this specific run's output to prevent overwriting
            run_output_dir = os.path.join(self.output_dir, filename.split('.')[0])

            try:
                orchestrator = Orchestrator(
                    data_path=file_path,
                    config_path=self.config_path,
                    output_dir=run_output_dir
                )

                orchestrator.load_data()
                orchestrator.run_analysis()
                orchestrator.save_results()

                # Run visualizer
                visualizer = Visualizer(run_output_dir)
                visualizer.create_dashboard(orchestrator.analysis_results, file_path)

                # Mark as processed
                self.mark_as_processed(filename)
                print(f"✅ Successfully processed {filename}")

            except Exception as e:
                print(f"❌ Failed to process {filename}: {e}")
                import traceback
                traceback.print_exc()

if __name__ == "__main__":
    # Assume script is run from the root of the repo
    import sys
    current_dir = os.path.dirname(os.path.abspath(__file__))
    ingestor = DataIngestor(current_dir)
    ingestor.run_batch()
