from langgraph import StateGraph , START , END
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict
from dotenv import load_dotenv
from fastapi import FastAPI
import os 
import json
import edge_tts
load_dotenv()



model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

EDGE_TTS_VOICE = os.getenv("EDGE_TTS_VOICE", "en-US-JennyNeural")
AUDIOS_DIR     = os.path.join(os.path.dirname(__file__), "audios")

