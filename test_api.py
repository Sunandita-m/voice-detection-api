import requests
import base64
import json

ENDPOINT = "http://localhost:8080/api/voice-detection"  # Changed to 8080
API_KEY = "hackathon-win-key-2024"

# Download sample_voice_1.mp3 from Google Drive link first!
def encode_audio_file(filepath):
    with open(filepath, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')

# If no audio file, use this dummy function
def create_dummy_audio():
    import wave, io
    frames = b'\x00\x00' * 16000
    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(16000)
        wav.writeframes(frames)
    return base64.b64encode(buffer.getvalue()).decode('utf-8')

# TRY THIS FIRST: Use the sample from Google Drive
try:
    audio_b64 = encode_audio_file("sample voice 1.mp3")
    print("✓ Using sample_voice_1.mp3")
except:
    audio_b64 = create_dummy_audio()
    print("⚠ Using dummy audio (download sample for better test)")

payload = {
    "language": "Tamil",
    "audioFormat": "mp3",
    "audioBase64": audio_b64
}

headers = {
    "Content-Type": "application/json",
    "x-api-key": API_KEY
}

print("Testing API...")
response = requests.post(ENDPOINT, json=payload, headers=headers)

print(f"Status: {response.status_code}")
print("Response:")
print(json.dumps(response.json(), indent=2))