# AI Collaboration Notes

This document summarizes the interaction between the candidate and the AI agent during the completion of this assignment.

## 🤖 Where the AI Performed Well

- **Data Synthesis & Schema Mapping:** The AI quickly ingested the complex Excel dataset and accurately identified the relationships between different sheets (e.g., linking the CRM Funnel to Platform Performance).
- **Modular Software Engineering:** The AI didn't just write a single script. Its first version was a modular system with a Detector, a Grower, an Orchestrator, and a Visualizer. Once the scope was clear, I had it consolidate that into one focused, config-driven module (`src/search_term_guard.py`), because the brief values a simple thing that runs over an ambitious thing that doesn't.
- **Automated Implementation of Complex Requirements:** The AI translated high-level business logic into working code without manual intervention: in the first version, duplicate-run tracking and timestamped outputs; in the final version, auto-apply vs. needs-approval tiers, a per-campaign spend cap, and a check that catches the inflated conversion signal.
- **Rapid Iteration:** The AI was able to pivot its entire approach, moving from a "detect-and-fix" mentality to a "risk-and-measurement" analytical framework, immediately following user feedback.

## ⚖️ Where the Candidate Overrode or Corrected the AI

- **Enforcing Analytical Rigor (The "Assumption" Correction):** Early in the session, the AI attempted to assign intent to data (e.g., "the Reddit campaign is a failure because the audience is wrong"). I overrode this, instructing the AI to move away from unsubstantiated assumptions and instead report on observed facts and measurement risks. This forced the AI to shift from a "cheerleader/critic" to a "senior analyst."
- **Judging on CRM Leads, Not Platform Conversions:** The AI's first engine ranked search terms by platform conversions. Those are inflated by the "Pricing Page View" conversion action added on Jul 2, so the engine recommended terms like "ai receptionist free" and flagged "ai receptionist for business" (8 CRM leads) as junk. I required every decision to be based on CRM leads.
- **Refining Keyword Strategy:** The AI's initial growth engine was too broad. I provided a critical business constraint: "Do not add 'free' keywords." I required the AI to implement a formal suppression list (the `junk_intent` patterns and `protected_terms` in `config.yaml`) to ensure that recommendations remained high-intent and commercially viable.
- **Correcting Structural Design:** When the AI's file management became nested and messy (two diverging copies of the engine, cache files, a README pointing to a missing script), I intervened to enforce a clean, professional directory structure that follows industry standards for software repositories.
- **Expanding the Scope of Automation:** I pushed the AI to go beyond a simple script and build a reusable tool. It runs from the command line, as a `/search-term-guard` command in Claude Code (`.claude/commands/`), from the Claude desktop app, and on a weekly cron schedule for hands-off operation (see `README.md`).

---

**Note to Interviewer:** The core value of this assignment was not just the final code, but the process of steering a highly capable agent through a complex, multi-step business problem by enforcing strict analytical standards.
