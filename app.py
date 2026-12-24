"""The web page. Run by Streamlit."""

import os

# Turn off CrewAI's usage tracking. These must be set before importing CrewAI.
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Type a topic. The agent searches the web and writes a report.")


def get_api_key():
    """Read the key from Streamlit secrets, so it never appears in the code."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return None


api_key = get_api_key()
if not api_key:
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings → Secrets.")
    st.stop()

with st.form("research_form"):
    topic = st.text_input(
        "Research topic",
        placeholder="e.g. Applications of data science in agriculture in Pakistan",
        max_chars=200,
    )
    submitted = st.form_submit_button("Generate report")

if submitted:
    if not topic.strip():
        st.warning("Please enter a topic first.")
        st.stop()

    with st.spinner("Researching... this can take 1 to 3 minutes."):
        try:
            report, sources = run_research(topic.strip(), api_key)
        except Exception as error:
            st.error(f"Something went wrong: {error}")
            st.info("If you see 'rate limit' or '429', wait a while and try again.")
            st.stop()

    if not sources:
        st.error(
            "The web search returned nothing, so no report is shown "
            "(it would not be based on real sources). Please try again shortly."
        )
        st.stop()

    source_list = "\n".join(f"- [{title}]({url})" for url, title in sources.items())
    # Saved in session_state so it stays on screen after clicking Download.
    st.session_state.report = f"{report}\n\n## Sources searched\n{source_list}"

if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report", st.session_state.report, file_name="report.md"
    )
