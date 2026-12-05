import os
import sys

# Add the current directory to sys.path so we can import the src module
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

import argparse
from orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(description="Relay Cloud Demand Gen Engine")
    parser.add_argument("--data", required=True, help="Path to the Excel dataset")
    parser.add_argument("--config", default="config.yaml", help="Path to the config file")
    parser.add_argument("--output", default="output", help="Directory to save results")

    args = parser.parse_args()

    # Resolve absolute paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    abs_data_path = os.path.abspath(args.data)
    abs_config_path = os.path.abspath(os.path.join(base_dir, args.config))
    abs_output_dir = os.path.abspath(args.output)

    # Initialize the orchestrator
    orchestrator = Orchestrator(
        data_path=abs_data_path,
        config_path=abs_config_path,
        output_dir=abs_output_dir
    )

    try:
        # 1. Load the data
        orchestrator.load_data()

        # 2. Run the analysis (Detection + Growth)
        orchestrator.run_analysis()

        # 3. Save the results (includes timestamped directory and narrative summary)
        orchestrator.save_results()

        print("\n✅ SUCCESS: All tasks completed.")

    except Exception as e:
        print(f"\n❌ ERROR: An error occurred during execution: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
