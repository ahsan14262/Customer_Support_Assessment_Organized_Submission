import json
from pathlib import Path
import pandas as pd
import streamlit as st
from support_system import load_customer_data, process_records, get_summary, get_critical_issues, build_ai_prompt

ROOT = Path(__file__).parent
DEFAULT_DATA = ROOT / "data" / "customer_complaints.csv"
AI_FILE = ROOT / "data" / "ai_sample_analysis.json"

st.set_page_config(page_title="Customer Support Issue Management", page_icon="🎧", layout="wide")
st.title("🎧 AI Powered Customer Support and Issue Management System")
st.caption("Python-based complaint processing with AI-assisted analysis and human validation.")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Choose a section", ["Dashboard", "Customer Complaints", "Python Classification", "AI Analysis", "Python vs AI", "Management Report"])
    st.divider()
    st.info("Demo dataset contains 24 fictional customer records.")

@st.cache_data
def load_default():
    return load_customer_data(DEFAULT_DATA)

uploaded = st.sidebar.file_uploader("Upload complaint CSV (optional)", type=["csv"])
try:
    if uploaded:
        data = pd.read_csv(uploaded)
        required = ["customer_id","customer_name","query_category","complaint_priority","complaint_text","customer_rating"]
        missing = [c for c in required if c not in data.columns]
        if missing:
            st.error("CSV is missing columns: " + ", ".join(missing))
            st.stop()
        data["customer_rating"] = pd.to_numeric(data["customer_rating"], errors="coerce").fillna(0).astype(int)
    else:
        data = load_default()
except Exception as e:
    st.error(f"Could not load data: {e}")
    st.stop()

processed = process_records(data)
summary = get_summary(processed)

if page == "Dashboard":
    st.subheader("Management Dashboard")
    a,b,c,d = st.columns(4)
    a.metric("Total complaints", summary["total_complaints"])
    a2 = summary["priority_counts"]
    b.metric("High priority", a2.get("High", 0))
    c.metric("Moderate priority", a2.get("Moderate", 0))
    d.metric("Low priority", a2.get("Low", 0))
    left,right = st.columns(2)
    with left:
        st.markdown("#### Complaints by category")
        st.bar_chart(pd.Series(summary["category_counts"], name="Complaints"))
    with right:
        st.markdown("#### Complaints by priority")
        st.bar_chart(pd.Series(summary["priority_counts"], name="Complaints"))
    st.markdown("#### Three critical issue areas (based on recorded high-priority complaints)")
    critical = get_critical_issues(processed)
    if critical:
        st.dataframe(pd.DataFrame(critical), use_container_width=True, hide_index=True)
    else:
        st.write("No high-priority complaints found.")

elif page == "Customer Complaints":
    st.subheader("Customer Complaint Records")
    category = st.selectbox("Filter by category", ["All"] + sorted(data["query_category"].unique().tolist()))
    priority = st.selectbox("Filter by priority", ["All", "High", "Moderate", "Low"])
    view = data.copy()
    if category != "All": view = view[view["query_category"] == category]
    if priority != "All": view = view[view["complaint_priority"] == priority]
    st.dataframe(view, use_container_width=True, hide_index=True)
    st.download_button("Download processed records as CSV", processed.to_csv(index=False).encode("utf-8"), "processed_customer_complaints.csv", "text/csv")

elif page == "Python Classification":
    st.subheader("Rule-Based Python Classification")
    st.write("The rules below use complaint keywords. They are transparent examples for learning and should be reviewed by a person.")
    st.dataframe(processed[["customer_id","query_category","python_category","complaint_priority","python_priority","category_match","priority_match"]], use_container_width=True, hide_index=True)
    st.caption(f"Category matches: {int(processed['category_match'].sum())}/{len(processed)} | Priority matches: {int(processed['priority_match'].sum())}/{len(processed)}")

elif page == "AI Analysis":
    st.subheader("AI-assisted analysis")
    st.write("Generate a privacy-conscious prompt, paste it into ChatGPT or Claude, then review the output against the original records.")
    prompt = build_ai_prompt(processed)
    st.download_button("Download AI prompt", prompt, "customer_support_ai_prompt.txt", "text/plain")
    st.text_area("Prompt to copy into your AI tool", prompt, height=260)
    if AI_FILE.exists():
        with open(AI_FILE, encoding="utf-8") as f:
            example = json.load(f)
        st.markdown("#### Included example AI analysis (illustrative)")
        st.warning("This is a prepared demonstration example. For your assessment, run the prompt in an AI tool and verify every finding against the dataset.")
        st.json(example)
    pasted = st.text_area("Paste your actual AI output here (optional)", height=180)
    if pasted:
        st.download_button("Download pasted AI output", pasted, "my_ai_analysis.txt", "text/plain")

elif page == "Python vs AI":
    st.subheader("Python vs AI comparison")
    st.write("The supplied sample AI JSON is an illustrative management analysis, not per-record ground truth. Enter AI classifications below after running your prompt.")
    compare = processed[["customer_id","query_category","python_category","complaint_priority","python_priority"]].copy()
    compare["ai_category"] = ""
    compare["ai_priority"] = ""
    edited = st.data_editor(compare, use_container_width=True, hide_index=True)
    if st.button("Calculate comparison"):
        category_known = edited["ai_category"].astype(str).str.strip() != ""
        priority_known = edited["ai_priority"].astype(str).str.strip() != ""
        if category_known.any():
            st.metric("Python vs AI category agreement", f"{(edited.loc[category_known,'python_category'].str.lower() == edited.loc[category_known,'ai_category'].str.lower()).mean()*100:.1f}%")
        if priority_known.any():
            st.metric("Python vs AI priority agreement", f"{(edited.loc[priority_known,'python_priority'].str.lower() == edited.loc[priority_known,'ai_priority'].str.lower()).mean()*100:.1f}%")
        st.download_button("Download comparison CSV", edited.to_csv(index=False).encode("utf-8"), "python_vs_ai_comparison.csv", "text/csv")

elif page == "Management Report":
    st.subheader("Final Management Report")
    st.markdown(f"**Total complaints:** {summary['total_complaints']}")
    st.markdown("**Category distribution**")
    st.dataframe(pd.DataFrame(list(summary["category_counts"].items()), columns=["Category","Count"]), hide_index=True)
    st.markdown("**Priority distribution**")
    st.dataframe(pd.DataFrame(list(summary["priority_counts"].items()), columns=["Priority","Count"]), hide_index=True)
    st.markdown("**Most critical issue areas**")
    st.dataframe(pd.DataFrame(get_critical_issues(processed)), hide_index=True)
    st.markdown("**Recommended actions**")
    st.markdown("- Review duplicate charges, failed payments, and refund status handling.\n- Improve courier tracking and escalation for missing parcels.\n- Strengthen product quality checks and defect reporting.\n- Use a shared support knowledge base and escalation rules.\n- Require a human agent to validate AI-generated replies before sending.")
    report = f"""CUSTOMER SUPPORT MANAGEMENT REPORT

Total complaints: {summary['total_complaints']}

Category distribution:
{pd.Series(summary['category_counts']).to_string()}

Priority distribution:
{pd.Series(summary['priority_counts']).to_string()}

Critical issue areas:
{pd.DataFrame(get_critical_issues(processed)).to_string(index=False)}

Recommendations:
1. Review duplicate charges, failed payments, and refund status handling.
2. Improve courier tracking and escalation for missing parcels.
3. Strengthen product quality checks and defect reporting.
4. Use a shared support knowledge base and escalation rules.
5. Require human validation before AI-generated replies are sent.

Limitations: Findings are based on a small, self-created sample. Keyword rules can misclassify nuanced language. AI outputs must be checked against original complaint records.
"""
    st.download_button("Download management report (TXT)", report, "management_report.txt", "text/plain")
