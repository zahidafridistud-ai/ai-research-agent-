"""Streamlit web page for the research agent."""

import os

# Turn off CrewAI's usage tracking. This must come BEFORE importing crewai.
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")


def get_api_key() -> str:
    """Read the Google AI Studio key from Streamlit secrets."""
    try:
        return st.secrets["AQ.Ab8RN6KtZMqq5HpBZuIxprPjgDOKLvNocmcm5q9FkTSq9z1YCQ"]
    except (KeyError, FileNotFoundError):
        return ""


api_key = get_api_key()
if not api_key:
    st.error('Gemini API key missing. Add GEMINI_API_KEY = "AQ.Ab8RN6KtZMqq5HpBZuIxprPjgDOKLvNocmcm5q9FkTSq9z1YCQ" in your app\'s Secrets.')
    st.stop()

with st.form("research_form"):
    topic = st.text_input(
        "Research topic",
        placeholder="e.g. Impact of AI on healthcare",
        max_chars=200,
    )
    submitted = st.form_submit_button("Generate report")

if submitted:
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Researching... this can take 1-2 minutes."):
            try:
                report, sources = run_research(topic.strip(), api_key)
                # Keep the result so it survives page reruns (e.g. after download)
                st.session_state["report"] = report
                st.session_state["sources"] = sources
            except Exception as error:
                st.session_state.pop("report", None)
                if "429" in str(error) or "RESOURCE_EXHAUSTED" in str(error):
                    st.error("Google's free limit was reached. Wait a minute and try again.")
                else:
                    st.error(f"Something went wrong: {error}")

if "report" in st.session_state:
    report = st.session_state["report"]
    sources = st.session_state["sources"]

    if sources:
        source_list = "\n".join(f"- [{title}]({link})" for link, title in sources.items())
        report = f"{report}\n\n## Sources found\n{source_list}"
    else:
        st.warning("No search results were retrieved, so please do not trust this report.")

    st.markdown(report)
    st.download_button(
        "Download report",
        data=report,
        file_name="research_report.md",
        mime="text/markdown",
    )
