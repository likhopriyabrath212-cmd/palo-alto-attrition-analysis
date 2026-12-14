import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Palo Alto Workforce Attrition Analytics", layout="wide"
)
st.title("Workforce Attrition Patterns & Risk Hotspot Analysis")
st.caption("Palo_Alto_Networks Workforce Analytics | Streamlit Dashboard")

df = pd.read_csv("Palo_Alto_Networks.csv")
df.columns = df.columns.str.strip()

# Attrition
if df["Attrition"].dtype == object:
  df["Attrition_Flag"] = (
      df["Attrition"]
      .astype(str)
      .str.strip()
      .str.lower()
      .isin(["yes", "1", "true", "attrition"])
      .astype(int)
  )
else:
  df["Attrition_Flag"] = (df["Attrition"] == 1).astype(int)

# Tenure buckets
if "YearsAtCompany" in df.columns:
  df["Tenure_Bucket"] = pd.cut(
      df["YearsAtCompany"],
      bins=[-1, 2, 5, 10, 50],
      labels=[
          "Early (0-2 yrs)",
          "Mid (3-5 yrs)",
          "Experienced (6-10 yrs)",
          "Senior (10+ yrs)",
      ],
  )

# Age groups 
if "Age" in df.columns:
  df["Age_Group"] = pd.cut(
      df["Age"],
      bins=[17, 29, 39, 49, 70],
      labels=["18-29", "30-39", "40-49", "50+"],
  )

# Sidebar Filters
st.sidebar.header("Filters")
filtered_df = df.copy()

if "Department" in filtered_df.columns:
  depts = ["All"] + sorted(
      filtered_df["Department"].dropna().astype(str).unique().tolist()
  )
  sel_dept = st.sidebar.selectbox("Department", depts)
  if sel_dept != "All":
    filtered_df = filtered_df[
        filtered_df["Department"].astype(str) == sel_dept
    ]

if "JobRole" in filtered_df.columns:
  roles = ["All"] + sorted(
      filtered_df["JobRole"].dropna().astype(str).unique().tolist()
  )
  sel_role = st.sidebar.selectbox("Job Role", roles)
  if sel_role != "All":
    filtered_df = filtered_df[filtered_df["JobRole"].astype(str) == sel_role]

if "Gender" in filtered_df.columns:
  genders = ["All"] + sorted(
      filtered_df["Gender"].dropna().astype(str).unique().tolist()
  )
  sel_gender = st.sidebar.selectbox("Gender", genders)
  if sel_gender != "All":
    filtered_df = filtered_df[filtered_df["Gender"].astype(str) == sel_gender]

if "BusinessTravel" in filtered_df.columns:
  travels = ["All"] + sorted(
      filtered_df["BusinessTravel"].dropna().astype(str).unique().tolist()
  )
  sel_travel = st.sidebar.selectbox("Business Travel", travels)
  if sel_travel != "All":
    filtered_df = filtered_df[
        filtered_df["BusinessTravel"].astype(str) == sel_travel
    ]

if "OverTime" in filtered_df.columns:
  ot_opts = ["All"] + sorted(
      filtered_df["OverTime"].dropna().astype(str).unique().tolist()
  )
  sel_ot = st.sidebar.selectbox("OverTime", ot_opts)
  if sel_ot != "All":
    filtered_df = filtered_df[filtered_df["OverTime"].astype(str) == sel_ot]

if "YearsAtCompany" in filtered_df.columns and not filtered_df.empty:
  min_yr = int(filtered_df["YearsAtCompany"].min())
  max_yr = int(filtered_df["YearsAtCompany"].max())
  if min_yr < max_yr:
    yr_range = st.sidebar.slider(
        "Tenure Range (YearsAtCompany)", min_yr, max_yr, (min_yr, max_yr)
    )
    filtered_df = filtered_df[
        (filtered_df["YearsAtCompany"] >= yr_range[0])
        & (filtered_df["YearsAtCompany"] <= yr_range[1])
    ]

# KPIs
st.subheader("1. Attrition Overview KPIs")
total_emp = len(filtered_df)
left_emp = int(filtered_df["Attrition_Flag"].sum()) if total_emp else 0
retained_emp = total_emp - left_emp
attr_rate = (left_emp / total_emp * 100) if total_emp else 0.0

early_rate_text = "N/A"
if "YearsAtCompany" in filtered_df.columns:
  early_df = filtered_df[filtered_df["YearsAtCompany"] <= 2]
  if len(early_df) > 0:
    early_rate_text = f"{early_df['Attrition_Flag'].mean() * 100:.2f}%"

workload_rate_text = "N/A"
workload_mask = pd.Series(False, index=filtered_df.index)
has_workload = False
if "OverTime" in filtered_df.columns:
  has_workload = True
  workload_mask = workload_mask | (
      filtered_df["OverTime"].astype(str).str.lower().isin(["yes", "1", "true"])
  )
if "BusinessTravel" in filtered_df.columns:
  has_workload = True
  workload_mask = workload_mask | (
      filtered_df["BusinessTravel"]
      .astype(str)
      .str.lower()
      .str.contains("frequent")
  )
if has_workload and workload_mask.sum() > 0:
  workload_rate_text = (
      f"{filtered_df.loc[workload_mask, 'Attrition_Flag'].mean() * 100:.2f}%"
  )

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Overall Attrition Rate", f"{attr_rate:.2f}%")
k2.metric("Employees Left / Retained", f"{left_emp} / {retained_emp}")
k3.metric("Total Filtered Employees", total_emp)
k4.metric("Early-Tenure Attrition (<=2 yrs)", early_rate_text)
k5.metric("Workload Attrition Index", workload_rate_text)

st.divider()

# Department & Role Heatmaps / Rates
st.subheader("2. Department & Role Risk Hotspots")
c_left, c_right = st.columns(2)

with c_left:
  if "Department" in filtered_df.columns and not filtered_df.empty:
    dept_rate = (
        filtered_df.groupby("Department", observed=False)["Attrition_Flag"].mean()
        * 100
    ).sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=dept_rate.values, y=dept_rate.index.astype(str), ax=ax)
    ax.set_title("Attrition Rate (%) by Department")
    ax.set_xlabel("Attrition Rate (%)")
    st.pyplot(fig)

with c_right:
  if (
      "Department" in filtered_df.columns
      and "JobRole" in filtered_df.columns
      and not filtered_df.empty
  ):
    piv = (
        filtered_df.pivot_table(
            index="JobRole",
            columns="Department",
            values="Attrition_Flag",
            aggfunc="mean",
            observed=False,
        )
        * 100
    )
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.heatmap(piv, annot=True, fmt=".1f", cmap="YlOrRd", ax=ax)
    ax.set_title("Attrition Rate Heatmap: JobRole vs Department (%)")
    st.pyplot(fig)
  elif "JobRole" in filtered_df.columns and not filtered_df.empty:
    role_rate = (
        filtered_df.groupby("JobRole", observed=False)["Attrition_Flag"].mean()
        * 100
    ).sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=role_rate.values, y=role_rate.index.astype(str), ax=ax)
    ax.set_title("Attrition Rate (%) by Job Role")
    ax.set_xlabel("Attrition Rate (%)")
    st.pyplot(fig)

st.divider()

# Demographic, Tenure & Workload Analysis
st.subheader("3. Demographics, Tenure & Workload Impact")
d_left, d_right = st.columns(2)

with d_left:
  demo_col = next(
      (
          c
          for c in ["Age_Group", "EducationField", "Education"]
          if c in filtered_df.columns
      ),
      None,
  )
  if demo_col and not filtered_df.empty:
    demo_rate = (
        filtered_df.groupby(demo_col, observed=False)["Attrition_Flag"].mean()
        * 100
    )
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=demo_rate.index.astype(str), y=demo_rate.values, ax=ax)
    ax.set_title(f"Attrition Rate (%) by {demo_col}")
    ax.set_ylabel("Attrition Rate (%)")
    plt.xticks(rotation=20)
    st.pyplot(fig)

with d_right:
  work_col = next(
      (
          c
          for c in [
              "Tenure_Bucket",
              "BusinessTravel",
              "OverTime",
              "YearsSinceLastPromotion",
          ]
          if c in filtered_df.columns
      ),
      None,
  )
  if work_col and not filtered_df.empty:
    work_rate = (
        filtered_df.groupby(work_col, observed=False)["Attrition_Flag"].mean()
        * 100
    )
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=work_rate.index.astype(str), y=work_rate.values, ax=ax)
    ax.set_title(f"Attrition Rate (%) by {work_col}")
    ax.set_ylabel("Attrition Rate (%)")
    plt.xticks(rotation=20)
    st.pyplot(fig)

st.divider()
st.subheader("4. Data Preview")
st.markdown(filtered_df.head(20).to_html(index=False), unsafe_allow_html=True)
