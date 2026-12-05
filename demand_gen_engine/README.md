# Relay Cloud Demand Gen Engine

An automated growth and remediation engine designed to manage marketing spend, detect waste, and identify growth opportunities.

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10+
- `pip install pandas openpyxl pyyaml`

### 2. Running the Engine (CLI)
To process a new dataset and generate reports, run:
```bash
python demand_gen_engine/run.py --data <path_to_dataset>
```

### 3. Using as a Claude Skill
If you have the [Claude Code CLI](httpss://claude.ai/code), you can add this engine as a custom skill. 

**To install:**
Add the following configuration to your local Claude settings:
```json
{
  "skills": [
    {
      "name": "run-growth-engine",
      "command": "cd /path/to/this/repo && ../venv/bin/python3 demand_gen_engine/run.py --data"
    }
  ]
}
```
**Usage in Claude:**
Once installed, you can simply type:
` /run-growth-engine path/to/your/data.xlsx `

### 4. Automating with Cron
To run this engine every hour and automatically process any new files dropped into the `/data` folder, add this to your crontab (`crontab -e`):

```text
0 * * * * cd /path/to/this/repo && /path/to/your/venv/bin/python3 demand_gen_engine/ingest.py
```

## 📂 Repository Contents
- `demand_gen_engine/` : The core engine source code.
- `diagnosis.md` : The analytical diagnosis of the current state.
- `plan.md` : The 3-month strategic budget and remediation plan.
- `PROCESSED_DATASETS.md` : A persistent log of all ingested data.
- `KNOWLEDGE_BASE.md` : Long-term strategic context and learned patterns.
- `/output` : Generated reports (Summaries, CSVs, and Interactive Dashboards).

## 🛠️ Architecture
The engine uses a three-layered approach:
1. **The Engine (Python)**: Performs the heavy lifting (Detection, Growth, and Visualization).
2. **The Skill (Claude CLI)**: Provides a seamless natural language interface.
3. **The Agent (Claude Persona)**: Acts as a strategic partner to interpret findings.
