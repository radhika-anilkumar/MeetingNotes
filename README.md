Meeting Notes & Action Items Extractor
This app allows users to upload meeting audio files and automatically extract:
 Transcript
 Summary
Action Items
Supports offline and open-source models using Whisper, Transformers, and optionally LangChain + Ollama for action item extraction.
Features
Upload meeting audio (.mp3, .wav, .m4a)
Transcribe audio using OpenAI Whisper (CPU-based, offline-capable)
Summarize transcript using Hugging Face Transformers 
Extract action items using:
Basic keyword-based logic
Or use local LLMs via LangChain + Ollama (e.g., llama2, mistral, etc.)
Folder Structure

meeting-notes-extractor/
│
├── app.py                        
├── .env                          
├── .gitignore
│
├── backend/
│   ├── transcription.py          
│   ├── summarizer.py             
│   └── action_extractor.py      
│
├── frontend/
│   └── notes.py                  
│
└── requirements.txt              


Installation
1. Clone the repo
git clone https://github.com/radhika-anilkumar/RagApplication.git
cd meeting-notes-extractor
2. Create virtual environment
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
3. Install dependencies

pip install -r requirements.txt
If you're using local LLMs via Ollama:
pip install langchain-community langchain-ollama
4. Install Whisper (CPU-friendly)

pip install openai-whisper

Usage
1. Run Streamlit app

streamlit run app.py

2. Upload your meeting audio file (e.g., .wav, .mp3)
The app will:
Show the Transcript
Generate a Summary
Highlight Action Items


Environment Setup
Create a .env file:
OPENAI_API_KEY=your_openai_key  # (Optional if you use OpenAI APIs)

Local LLM (optional)
If you're using LangChain + Ollama:
Install and run Ollama:
ollama run llama2
Enable in action_extractor.py:
from langchain_ollama import OllamaLLM
llm = OllamaLLM(model="llama2")

Example Output
Section
Example
Transcript
"Today we discussed the new timeline..."
Summary
"Team reviewed project milestones..."
Action Items
"- Finalize draft by Friday
- Schedule client review"


📄 License
This project is free to use and adapt.

