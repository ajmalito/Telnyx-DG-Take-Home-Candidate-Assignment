# Demand Gen Diagnosis: Relay Cloud

## 🚨 Critical Issues & Remediation

### 1. Conversion Reporting Discrepancy (High Impact)
* **The Issue**: A significant gap exists between platform-reported conversions and CRM-recorded leads. In September 2026, the `GS - Brand` campaign alone showed a gap of **154 conversions** that never reached the CRM.
* **The Risk**: This creates a false sense of performance. Marketing-led decisions are being made based on "noisy" data (e.g., view-throughs or soft conversions) rather than actual revenue-driving events.
* **Remediation**: Transition "Brand" and "Retargeting" campaigns from "All Site Visitors" to "High-Intent Lead Actions" (e.g., Form Submissions) to align platform signals with CRM reality.

### 2. Search Intent Mismatch (High Impact)
* **The Issue**: High-intent search terms are being diluted by low-intent, high-volume queries.
* **The Evidence**: Significant spend is being consumed by terms like `"ai receptionist free"`, `"call center jobs remote"`, and `"ai voice generator free"`.
* **The Risk**: This is a direct leak in the budget, where capital intended for enterprise pipeline is being spent on consumers and job-seekers.
* **Remediation**: Implement a robust negative keyword list and shift from "Broad Match" to "Phrase/Exact Match" for Non-Brand campaigns.

### 3. Engagement Decay (Medium Impact)
* **The Issue**: Significant drop in session quality for programmatic (PG) channels.
* **The Evidence**: `INF - PG - Display Awareness` sessions dropped to **3-4 seconds** in July 2026, compared to the 81s median.
* **The Risk**: High "vanity" impressions are being bought that result in zero actual interest or engagement.
* **Remediation**: Pivot display spend from broad programmatic to high-affinity developer/engineering contexts.

### 4. Measurement Gap: Inference API (Medium Impact)
* **The Issue**: There is no direct link between top-of-funnel awareness spend and the product-led revenue (usage) for the Inference API.
* **The Risk**: We cannot prove the ROI of the Inference API spend because the "Signups" (Leads) are disconnected from "Active Keys" (Usage).
* **Remediation**: Implement a PQL (Product Qualified Lead) framework to track the conversion from "Signup" $\rightarrow$ "First API Call" $\rightarrow$ "Usage Revenue".
