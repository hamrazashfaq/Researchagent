# AI Research Agent

A single CrewAI agent that searches the web (ddgs) and writes a report,
using `openai/gpt-oss-120b` on Groq, with a Streamlit interface.

## Deploy on Streamlit Community Cloud
1. Get a free API key at https://console.groq.com/keys
2. Upload these files to a GitHub repository.
3. At https://share.streamlit.io create an app: branch `main`, main file `app.py`.
4. In **Advanced settings** choose Python **3.12** and add the secret:
   `GROQ_API_KEY = "your_key"`
5. Click **Deploy**.
