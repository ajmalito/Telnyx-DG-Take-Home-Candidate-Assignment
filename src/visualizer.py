import pandas as pd
import os

class Visualizer:
    """
    The Visualizer class creates an interactive HTML dashboard.
    It uses Plotly.js via CDN to ensure high interactivity without
    heavy server-side dependencies.
    """

    def __init__(self, output_dir):
        self.output_dir = output_dir

    def create_dashboard(self, analysis_results, data_path):
        """
        Generates a single-page interactive HTML dashboard.
        """
        print("--- Generating Dashboard ---")

        # 1. Prepare Data for Charts
        # Chart 1: Search Waste by Cost
        search_waste = analysis_results['search_waste']

        # Chart 2: Conversion Gaps
        conv_gaps = analysis_results['conversion_gaps']

        # Chart 3: Top Winners
        winners = analysis_results['winners']

        # Generate the HTML string
        html_content = self._generate_html(search_waste, conv_gaps, winners)

        output_path = os.path.join(self.output_dir, "dashboard.html")
        with open(output_path, "w") as f:
            f.write(html_content)

        print(f"Dashboard saved to: {output_path}")

    def _generate_html(self, search_waste, conv_gaps, winners):
        """
        Returns the HTML string with embedded Plotly.js.
        """
        # Convert DataFrames to JSON for Plotly
        search_waste_json = search_waste.to_json(orient='records')
        conv_gaps_json = conv_gaps.to_json(orient='records')
        winners_json = winners.to_json(orient='records')

        return f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Relay Cloud: Growth Dashboard</title>
            <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
            <style>
                body {{ font-family: sans-serif; margin: 40px; background-color: #f4f4f9; }}
                .card {{ background: white; padding: 20px; margin-bottom: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
                h1 {{ color: #333; }}
                .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
                @media (max-width: 800px) {{ .grid {{ grid-template-columns: 1fr; }} }}
            </style>
        </head>
        <body>
            <h1>Relay Cloud: Growth & Remediation Dashboard</h1>

            <div class="grid">
                <div class="card">
                    <h3>⚠️ Search Waste (Top Terms by Cost)</h3>
                    <div id="waste-chart"></div>
                </div>
                <div class="card">
                    <h3>📉 Conversion Discrepancy (Gaps)</h3>
                    <div id="gap-chart"></div>
                </div>
                <div class="card">
                    <h3>🏆 Top Performing Terms (Winners)</h3>
                    <div id="winner-chart"></div>
                </div>
            </div>

            <script>
                const searchWaste = {search_waste_json};
                const convGaps = {conv_gaps_json};
                const winners = {winners_json};

                // Waste Chart
                Plotly.newPlot('waste-chart', [{{
                    x: searchWaste.map(d => d['Search Term']),
                    y: searchWaste.map(d => d['Cost ($)']),
                    type: 'bar',
                    marker: {{ color: '#e74c3c' }}
                }}], {{ margin: {{ t: 0 }} }});

                // Gap Chart
                Plotly.newPlot('gap-chart', [{{
                    x: convGaps.map(d => d['Month']),
                    y: convGaps.map(d => d['Conv Gap']),
                    type: 'bar',
                    marker: {{ color: '#f39c12' }}
                }}], {{ margin: {{ t: 0 }} }});

                // Winner Chart
                Plotly.newPlot('winner-chart', [{{
                    x: winners.map(d => d['Search Term']),
                    y: winners.map(d => d['efficiency_score']),
                    type: 'bar',
                    marker: {{ color: '#2ecc71' }}
                }}], {{ margin: {{ t: 0 }} }});
            </script>
        </body>
        </html>
        """
