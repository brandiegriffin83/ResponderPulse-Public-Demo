            "previous": dprev, "outside": dout,
        }
    demo_answer = st.session_state.get("rp_full_demo_result")
    if demo_answer:
        st.subheader("📊 Demonstration Outcome — My Results")
        a, b, c = st.columns(3)
        a.metric("Stress", f'{demo_answer["stress"]}/10')
        b.metric("Sleep", f'{demo_answer["sleep"]}/10')
        c.metric("Energy", f'{demo_answer["energy"]}/10')
        outcome = detect_wellness_trend(demo_answer["stress"], demo_answer["sleep"], demo_answer["energy"])
        if str(outcome).startswith("Elevated wellness"):
            st.warning("**Elevated wellness trend detected.** Awareness only; this is not a diagnosis or fitness-for-duty assessment.")
        else:
            st.success("**No elevated wellness trend detected.** Awareness only; this does not rule out a need for support.")
        st.write("**Rule output:**", outcome)
        st.caption("The project's trend rule uses stress, sleep, and energy. The other six responses help tailor optional suggestions; they do not change this rule.")
        with st.expander("📋 Review all nine fictional answers", expanded=True):
            st.dataframe([
                {"Question": "Stress Level", "Response": demo_answer["stress"]},
                {"Question": "Sleep Quality", "Response": demo_answer["sleep"]},
                {"Question": "Energy Level", "Response": demo_answer["energy"]},
                {"Question": "Overall Mood", "Response": demo_answer["mood"]},
                {"Question": "Workload", "Response": demo_answer["workload"]},
                {"Question": "Support", "Response": demo_answer["supported"]},
                {"Question": "Mental Preparedness", "Response": demo_answer["prepared"]},
                {"Question": "Previous Shift Impact", "Response": demo_answer["previous"]},
                {"Question": "Outside-of-Work Wellness", "Response": demo_answer["outside"]},
            ], use_container_width=True, hide_index=True)
        st.subheader("💡 Personalized Supportive Suggestions")
        for tip_title, tip_description in suggestions(
            demo_answer["stress"], demo_answer["sleep"], demo_answer["energy"],
            demo_answer["workload"], demo_answer["mood"], demo_answer["supported"],
            demo_answer["prepared"], demo_answer["previous"], demo_answer["outside"]
        ):
            with st.container(border=True):
                st.markdown(f"**{tip_title}**")
                st.write(tip_description)
    else:
        st.info("Complete the nine demo questions above and select **Show My Demo Outcome** to reveal the results and personalized suggestions.")

    st.divider()
    st.header("🫧 Wellness Toolkit Demonstration")
    st.write("The full breathing timer, optional journal, grounding exercise, and encouragement features remain available on the **Wellness Toolkit** page.")
    with st.expander("🌬️ Breathing exercise"):
        st.write("Demonstrate a gentle 4-second inhale and 6-second exhale. Use the interactive 30-, 60-, or 120-second timer on Wellness Toolkit.")
    with st.expander("🧭 Quick grounding"):
        st.write("Notice five things you see, four you can feel, three you hear, two you smell, and one you taste. Skip anything uncomfortable.")
    with st.expander("📝 Optional reflection"):
        st.write("The toolkit offers optional journaling choices and a temporary reflection area. Do not enter personal or sensitive information during the demo.")
    with st.expander("💌 Encouragement"):
        st.write("Use the **Show another message** button on Wellness Toolkit to demonstrate supportive messages.")

    st.header("🔗 Support Resources Demonstration")
    st.write("**Peer support:** Reach out to a trusted peer or designated peer-support team.")
    st.write("**Employee assistance:** Ask your organization for its official employee assistance program (EAP) contact.")
    st.write("**HCC Police Dispatch:** 713-718-8888 for on-duty assistance under established procedures.")
    st.write("**Crisis support (U.S.):** Call or text **988**. For immediate emergencies, call **911**.")
    st.caption("The prototype does not automatically contact any of these services.")

    st.header("👥 Coordinator Overview Demonstration")
    st.write("The coordinator page shows **aggregate counts from this visitor’s current test session only**, not other visitors’ responses or individual employee details.")
    st.info("Any support-related action requires qualified human review. No automatic disciplinary, employment, medical, or fitness-for-duty decisions.")

    st.header("🛡️ Privacy, Fallback, and Demo Limitations")
    st.write("The interactive questions on this Demo page use the **local rule only**. They do not call the cloud API and do not save a CSV record.")
    st.write("This public test build uses the validated local wellness rule only; no check-in answers are sent to Google Colab or other external APIs.")
    st.warning("Use fictional examples only. The current prototype does not provide authentication, role-based access, or secure storage for real employee data.")


# Final contrast override, shared by every page and both themes.
st.markdown("""
<style>
.stApp [data-testid="stAlert"],
.stApp [data-testid="stAlertContainer"],
.stApp [data-testid="stAlert"] [role="alert"] {
    background: #EAF3FF !important;
    border-radius: 12px !important;
    color: #102F59 !important;
}
.stApp [data-testid="stAlert"] *,
.stApp [data-testid="stAlertContainer"] *,
.stApp [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stAlert"] [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #102F59 !important;
    -webkit-text-fill-color: #102F59 !important;
    opacity: 1 !important;
}
.stApp [data-testid="stAlert"] a,
.stApp [data-testid="stAlertContainer"] a {
    color: #1456A0 !important;
    -webkit-text-fill-color: #1456A0 !important;
    text-decoration: underline !important;
}
.stApp [data-testid="stSlider"] [role="slider"] {
    background-color: #F4BE35 !important;
    border-color: #F4BE35 !important;
    box-shadow: 0 0 0 3px #F4BE3533 !important;
}
.stApp [data-testid="stSlider"] [data-testid="stSliderThumbValue"] {
    font-weight: 800 !important;
}
.stApp .resource, .stApp .support-item {
    background: #EAF3FF !important;
    color: #102F59 !important;
}
.stApp .resource *, .stApp .support-item * {
    color: #102F59 !important;
    -webkit-text-fill-color: #102F59 !important;
}
.stApp .resource a, .stApp .support-item a {
    color: #1456A0 !important;
    -webkit-text-fill-color: #1456A0 !important;
    text-decoration: underline !important;
}
</style>
""", unsafe_allow_html=True)
