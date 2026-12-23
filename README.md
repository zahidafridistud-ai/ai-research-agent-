# AI Research Agent

A single CrewAI agent that searches the web with DuckDuckGo and writes a report,
using the `gemini-3.5-flash-lite` model from Google AI Studio and a Streamlit web page.

## Files
| File | What it does |
|---|---|
| `app.py` | The web page |
| `agent.py` | The research agent |
| `search_tool.py` | DuckDuckGo search |
| `requirements.txt` | Libraries to install |

## Deploy on Streamlit Community Cloud
1. Get a free API key at https://aistudio.google.com/apikey
2. Upload these files to a GitHub repository.
3. At https://share.streamlit.io choose **Create app** and select the repository.
   Set the main file path to `app.py`.
4. Open **Advanced settings**, choose **Python 3.12**, and paste into Secrets:

       GEMINI_API_KEY = "your-key-here"

5. Click **Deploy**.

Never write your API key in any file in this repository.
