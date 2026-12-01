import streamlit as st
from goverance_rules import assess_ai_system
st.title ("AI Ethics and Governance Assesment")
st.write("Ethics details about the AI system to generate")
st.write("a preliminary assessment of the AI system's ethical and governance risks.")

tool_name = st.text_input(" AI Tool Name")
purpose = st.text_input("Purpose of the AI Tool")
personal_data = st.checkbox("Does the AI system process personal data?")
sensitive_data = st.checkbox("Does the AI system process sensitive data?")
automated_decision_making = st.checkbox("Does the AI system involve automated decision making?")
human_review = False

if automated_decision_making:
    st.warning("Automated decision making may pose ethical and governance risks.")
    st.write("Consider the risks of bias, unfair outcomes, and inadequate accountability.")
    human_review = st.checkbox("Is there a human review or oversight mechanism in place?")
    
risk_level = st.selectbox("Select the risk level of the AI system", ["Low", "Medium", "High"])
if st.button("Assess Risk"):
    data = {
        "tool_name": tool_name,
        "purpose": purpose,
        "personal_data": personal_data,
        "sensitive_data": sensitive_data,
        "automated_decision_making": automated_decision_making,
        "human_review": human_review,
        "risk_level": risk_level
    }
    issues = assess_ai_system(data)
    
    st.header("AI ETHICS AND GOVERNANCE RISK ASSESSMENT")
    st.write(f"**AI Tool Name:** {tool_name}")
    st.write(f"**Purpose of the AI Tool:** {purpose}")
    if issues:
        st.write("**Ethical and Governance Risks Identified:**")
        st.write("The following ethical and governance risks have been identified based on the provided information:")
        for issue in issues:
            st.warning(issue)
    else:
        st.success("No significant ethical or governance risks identified based on the provided information.")

    st.subheader("Recommendations:")
    if automated_decision_making and not human_review:
        st.info("Add a human review or oversight mechanism for automated decisions.")
    if personal_data or sensitive_data:
        st.info("Implement privacy and data protection measures for personal and sensitive data.")
    st.info("Review the AI system regularly and conduct periodic governance audits.")
