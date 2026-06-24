Risk Assessment Dashboard
Project Overview

This project is a Python-based Risk Assessment Dashboard built for a fictional organization to identify, score, prioritize, and visualize organizational risks. The purpose of this project is to demonstrate how Governance, Risk, and Compliance teams can use structured risk data to support better decision-making, communicate risk exposure, and track remediation priorities.

The dashboard uses a risk register as the source data and applies a Likelihood x Impact scoring model to calculate inherent risk. It also calculates residual risk by factoring in mitigation effectiveness, allowing users to understand how much risk remains after controls are applied.

This project reflects a common GRC workflow: collecting risk data, assigning risk owners, evaluating control effectiveness, and presenting risk insights in a clear, executive-friendly format.

Scenario

The project is based on a fictional organization managing risks across multiple domains, including:

Cybersecurity
Operational Risk
Regulatory Risk
Vendor Risk
Physical Risk

Each risk is documented in a structured risk register with details such as likelihood, impact, owner, mitigation strategy, mitigation effectiveness, and current remediation status.

Objectives

The main objectives of this project are to:

Build a structured risk register using realistic organizational risk scenarios
Apply a formal risk scoring methodology using Likelihood x Impact
Calculate residual risk after mitigation controls are applied
Classify risks as Low, Medium, High, or Critical
Visualize risk exposure through charts and dashboards
Support prioritization of high-risk items for remediation
Demonstrate how Python can be used to automate GRC reporting
Tools and Technologies Used
Python
pandas
matplotlib
seaborn
CSV
VS Code
GitHub
Risk Scoring Methodology

This project uses a simple but effective risk scoring model:

Inherent Risk Score = Likelihood x Impact

Likelihood and Impact are scored on a 1–5 scale:

1 = Low
2 = Minor
3 = Moderate
4 = Significant
5 = Severe

The dashboard also calculates residual risk using mitigation effectiveness:

Residual Risk = Inherent Risk Score x (1 - Mitigation Effectiveness)

Risk ratings are assigned using the following thresholds:

Critical: 20–25
High: 12–19
Medium: 6–11
Low: 1–5

This approach helps show the difference between raw risk exposure and the remaining risk after controls are considered.

Dashboard Visualizations

The project includes multiple visualizations to support risk analysis and reporting:

Risk Heat Map

Displays risks based on likelihood and impact, helping identify which risks require immediate attention.

Top 10 Risks Bar Chart

Ranks the highest risks by score so stakeholders can quickly understand which risks should be prioritized.

Risk by Category Chart

Shows how risks are distributed across different risk domains such as cybersecurity, operational, vendor, regulatory, and physical risk.

Remediation Status Chart

Tracks whether risks are open, in progress, or mitigated, helping support ongoing risk management and accountability.

Key Deliverables

This repository includes:

Risk register CSV file
Python script for scoring and analysis
Risk heat map visualization
Top 10 risks chart
Risk category distribution chart
Remediation status chart
Screenshots of dashboard outputs
Documentation explaining the methodology
Skills Demonstrated

This project demonstrates hands-on experience in:

Risk register development
Risk scoring and prioritization
Residual risk analysis
Control effectiveness evaluation
GRC reporting
Data visualization
Python automation
Executive risk communication
Risk-based decision-making
Business Value

This dashboard helps translate raw risk data into actionable insights. Instead of manually reviewing a spreadsheet, stakeholders can quickly identify the highest-risk areas, understand whether controls are reducing exposure, and track remediation progress.

For a GRC team, this type of dashboard supports better governance by improving visibility into organizational risk, strengthening accountability through assigned risk owners, and helping leadership focus resources on the most critical risks.
