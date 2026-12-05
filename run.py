import argparse
import os
import sys

# Add the current directory to sys.path so we can import the src module
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(description="Relay Cloud Demand Gen Engine")
    parser.add_argument("--data", required=True, help="Path to the Excel dataset")
    parser.add_argument("--config", default="config.yaml", help="Path to the config file")
    parser.add_argument("--output", default="output", help="Directory to save results")

    args = parser.parse_args()

    # Initialize the orchestrator
    # Note: we use the absolute path for config relative to the run.py
    config_path = os.path.join(os.path.dirname(__file__), args.config)

    orchestrator = Orchestrator(
        data_path=args.data,
        config_path=config_path,
        output_dir=args.output
    )

    try:
        # 1. Load the data
        orchestrator.load_data()

        # 2. Run the analysis (Detection + Growth)
        orchestrator.run_analysis()

        # 3. Generate the outputs (CSV, MD, and HTML Dashboard)
        orchestrator.save_results()

        # 4. Run the visualizer (The Dashboard)
        from visualizer import Visualizer
        visualizer = Visualizer(orchestrator.output_dir)
        visualizer.create_dashboard(orchestrator.analysis_results, args.data)

        print("\n✅ SUCCESS: All tasks completed. Check the /output folder for results.")

    except Exception as e:
        print(f"\n❌ ERROR: An error occurred during execution: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
EOF
