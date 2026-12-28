import os
import streamlit as st

from research_agent import run_research


# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide"
)


# Application heading
st.title("🔬 AI Research Agent")

st.write(
    "Enter a research topic and let AI "
    "search the internet and generate a report."
)

st.divider()


# Groq API configuration
try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

except Exception:
    st.error("Groq API key is missing. Configure it in Streamlit Secrets.")
    st.stop()


# Research topic input
topic = st.text_area(
    "Enter your research topic:",
    placeholder="Example: Artificial Intelligence in Healthcare"
)


# Generate report button
if st.button("Generate Research Report"):

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        try:
            with st.spinner("Researching your topic..."):

                report = run_research(topic.strip())

            st.success("Research completed!")

            st.session_state["report"] = report

        except Exception as error:

            st.error(f"An error occurred: {error}")


# Display report
if "report" in st.session_state:

    st.subheader("Your Research Report")

    st.markdown(st.session_state["report"])

    st.download_button(
        "Download Report",
        data=st.session_state["report"],
        file_name="research_report.md",
        mime="text/markdown"
    )


# Footer
st.divider()

st.caption("Built with CrewAI, Groq and Streamlit")
