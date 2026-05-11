# from fastapi import FastAPI
# from pydantic import BaseModel
# from fastapi.responses import JSONResponse
# import base64
# import tempfile
# import os
# import subprocess
# from langchain_google_genai import ChatGoogleGenerativeAI
# app = FastAPI()


# model=ChatGoogleGenerativeAI("gemini-2.5-flash")

# class STTRequest(BaseModel):
#     audio: str  # base64 audio


# class TTSRequest(BaseModel):
#     message: str

# @app.post("/sts")
# async def sts(req: STTRequest):

#     audio_bytes = base64.b64decode(req.audio)

#     with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as tmp:
#         tmp.write(audio_bytes)
#         tmp_in = tmp.name

#     tmp_out = tmp_in.replace(".webm", ".wav")

#     try:
#         # convert audio to wav
#         subprocess.run(
#             ["ffmpeg", "-y", "-i", tmp_in, tmp_out],
#             capture_output=True,
#             check=True
#         )


#         with open(tmp_out, "rb") as af:
#             audio_data = af.read()

#         resp = model.generate_content([
#             "Transcribe this audio accurately. Return ONLY text.",
#             {"mime_type": "audio/wav", "data": audio_data},
#         ])

#         text = resp.text.strip()

#     except Exception as e:
#         return JSONResponse({"error": str(e), "text": ""})

#     finally:
#         for p in (tmp_in, tmp_out):
#             if os.path.exists(p):
#                 os.remove(p)

#     return JSONResponse({"text": text})


# @app.post("/tts")
# async def tts(req: TTSRequest):

#     user_message = req.message

#     if not user_message:
#         return JSONResponse({"text": ""})

#     try:
#         resp = model.generate_content([
#             "You are a helpful assistant. Reply briefly and clearly.",
#             user_message
#         ])

#         reply = resp.text.strip()

#     except Exception as e:
#         return JSONResponse({"error": str(e), "text": ""})

#     return JSONResponse({"text": reply})