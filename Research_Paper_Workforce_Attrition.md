# Workforce Attrition Patterns and Risk Hotspot Analysis at Palo_Alto_Networks

## 1. Abstract
This study analyzes workforce attrition across **1,470 employees** (237 exits; **16.12%** overall attrition rate; 1,233 retained) to identify high-risk departments, job roles, early-tenure vulnerabilities, and workload hotspots[cite: 20, 21]. Using Python (`pandas`, `matplotlib`, `seaborn`) and an interactive **Streamlit** dashboard, we evaluate attrition patterns across departments, job roles, demographics, tenure buckets, and workload indicators (overtime and business travel)[cite: 12, 20]. Results highlight elevated early-tenure attrition (**29.82%** for employees with `<= 2` years of tenure) and elevated workload-linked attrition (**26.36%**), supporting targeted retention interventions[cite: 20, 21].

## 2. Introduction & Problem Statement
In high-skill, fast-paced technology and cybersecurity environments such as Palo Alto Networks, unplanned employee exits disrupt project continuity, increase hiring and training costs, and risk losing critical institutional and technical knowledge[cite: 3, 20]. Identifying *where* and *why* attrition concentrates allows leadership to shift from reactive backfilling to proactive retention[cite: 12].

## 3. Data & Analytical Methodology (EDA)
- **Dataset Scope:** `Palo_Alto_Networks.csv` comprising 1,470 employee records across demographic, organizational, compensation/rate, satisfaction, and tenure/workload attributes[cite: 20, 21].
- **Data Validation & Preparation:** Standardized the binary target (`Attrition`: 0 = retained, 1 = exited), verified record counts, and engineered analytical groupings including tenure buckets (`Early (0-2 yrs)`, `Mid (3-5 yrs)`, `Experienced (6-10 yrs)`, `Senior (10+ yrs)`) and workload indicators (overtime and frequent business travel)[cite: 11, 12, 15].
- **Interactive Analytics:** Built a Streamlit application (`app.py`) with sidebar filters (`Department`, `JobRole`, `Gender`, `BusinessTravel`, `OverTime`, and `YearsAtCompany` slider), KPI cards, department/role comparison charts and heatmaps, and demographic/tenure/workload breakdowns[cite: 12, 20].

## 4. Key Findings & Risk Hotspots
- **Baseline Attrition:** Overall attrition stands at **16.12%** (237 of 1,470 employees), establishing the benchmark against which sub-groups are compared[cite: 20, 21].
- **Department & Role Hotspots:** Department comparisons and role-by-department heatmaps highlight elevated exit intensity in *Sales* and *Human Resources* departments as well as specific roles such as *Sales Executive*, *Laboratory Technician*, and *Human Resources*[cite: 20].
- **Early-Tenure Vulnerability:** Employees with `<= 2` years at the company exhibit a **29.82%** attrition rate—nearly double the overall baseline—indicating early onboarding, expectation alignment, or role-fit friction[cite: 20, 21].
- **Workload & Mobility Pressure:** The workload attrition index reaches **26.36%**, indicating that high workload intensity (overtime and frequent travel) is a significant risk factor for turnover[cite: 12, 20, 21].

## 5. Recommendations
1. **Strengthen First-24-Month Onboarding & Check-Ins:** Pair early-tenure hires with structured onboarding milestones, clear career paths, and 30/60/90/180-day manager check-ins to reduce the 29.82% early-tenure attrition rate[cite: 20].
2. **Monitor & Balance High-Workload Roles:** Track overtime and frequent travel across high-intensity teams, rebalance sprint/project loads, and review compensation/recognition for high-attrition roles[cite: 12, 20].
3. **Targeted Retention Reviews in Hotspot Segments:** Conduct stay interviews and role-specific skill/growth reviews in departments and job roles showing above-average attrition intensity[cite: 12, 20].

## 6. Conclusion
Diagnostic workforce analytics provides an objective foundation for reducing avoidable attrition[cite: 12]. By combining KPI monitoring, interactive filtering, and risk hotspot visualization, HR and operational leaders can prioritize retention efforts where impact and risk are highest[cite: 12, 20].