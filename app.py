from flask import Flask, request, jsonify, send_from_directory, send_file
import edge_tts
import asyncio
import io
import re

app = Flask(__name__, static_folder="static")

VOICES = [
    {"id": "hi-IN-MadhurNeural", "name": "मधुर (पुरुष)", "lang": "Hindi", "gender": "Male", "style": "कहानी / सामान्य"},
    {"id": "hi-IN-PowerMotivational", "name": "Power Motivational (दमदार हिंदी पुरुष)", "lang": "Hindi", "gender": "Male", "style": "धीमी, गहरी प्रेरक प्रस्तुति"},
    {"id": "hi-IN-SwaraNeural", "name": "स्वरा (महिला)", "lang": "Hindi", "gender": "Female", "style": "कहानी / सामान्य"},
    {"id": "en-US-GuyNeural", "name": "Guy (पुरुष)", "lang": "English", "gender": "Male", "style": "गहरी पुरुष आवाज"},
    {"id": "en-US-JennyNeural", "name": "Jenny (महिला)", "lang": "English", "gender": "Female", "style": "सामान्य"},
    {"id": "en-IN-PrabhatNeural", "name": "प्रभात (भारतीय पुरुष)", "lang": "English/Indian", "gender": "Male", "style": "भारतीय अंग्रेज़ी"},
    {"id": "en-IN-NeerjaNeural", "name": "नीरजा (भारतीय महिला)", "lang": "English/Indian", "gender": "Female", "style": "भारतीय अंग्रेज़ी"},
]

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

@app.get("/manifest.json")
def manifest():
    return send_from_directory("static", "manifest.json")

@app.get("/sw.js")
def sw():
    return send_from_directory("static", "sw.js")

@app.get("/api/voices")
def voices():
    return jsonify(VOICES)

@app.post("/api/tts")
def tts():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    voice = data.get("voice") or "hi-IN-MadhurNeural"
    rate = int(data.get("rate", 0))
    pitch = int(data.get("pitch", 0))
    if not text:
        return jsonify({"error": "कृपया पहले टेक्स्ट लिखें।"}), 400
    if len(text) > 5000:
        return jsonify({"error": "एक बार में अधिकतम 5,000 अक्षर डालें।"}), 400
    allowed = {v["id"] for v in VOICES}
    if voice not in allowed:
        return jsonify({"error": "चुनी गई आवाज उपलब्ध नहीं है।"}), 400
    # Power Motivational is a delivery preset, not a cloned real-person voice.
    if voice == "hi-IN-PowerMotivational":
        voice = "hi-IN-MadhurNeural"
    rate = max(-50, min(50, rate))
    pitch = max(-50, min(50, pitch))
    async def make_audio():
        communicate = edge_tts.Communicate(
            text, voice,
            rate=f"{rate:+d}%",
            pitch=f"{pitch:+d}Hz"
        )
        output = io.BytesIO()
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                output.write(chunk["data"])
        output.seek(0)
        return output
    try:
        audio = asyncio.run(make_audio())
        return send_file(audio, mimetype="audio/mpeg", as_attachment=False, download_name="ai-boli.mp3")
    except Exception as e:
        return jsonify({"error": "आवाज़ तैयार नहीं हो सकी। इंटरनेट कनेक्शन जाँचकर दोबारा कोशिश करें।", "detail": str(e)[:250]}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
