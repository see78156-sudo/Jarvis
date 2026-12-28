"""Jarvis voice: turns text into speech with Gemini TTS and returns WAV bytes.

Settings (all optional, set them as Render environment variables):
  TTS_MODELS    comma separated list, tried in order
  TTS_VOICE     prebuilt voice name for Jarvis, e.g. Charon, Orus, Puck
  TTS_STYLE     tone description for Jarvis
  TTS_PER_USER  max voice requests per user per window (default 60)
  TTS_WINDOW    window in seconds (default 600)
  TTS_DAILY     max voice requests per day for everyone (default 1500)
"""
import base64
import io
import os
import threading
import time
import wave
from collections import defaultdict, deque

from google.genai import types

MAX_CHARS = int(os.environ.get("TTS_MAX_CHARS", "600"))
MODELS = [m.strip() for m in os.environ.get(
    "TTS_MODELS",
    "gemini-3.8-flash-tts,gemini-3.1-flash-tts-preview,gemini-2.5-flash-preview-tts",
).split(",") if m.strip()]
VOICE = os.environ.get("TTS_VOICE", "Charon").strip() or "Charon"
STYLE = os.environ.get("TTS_STYLE", "calm, confident and professional").strip()
PER_USER = int(os.environ.get("TTS_PER_USER", "60"))
WINDOW = int(os.environ.get("TTS_WINDOW", "600"))
DAILY = int(os.environ.get("TTS_DAILY", "1500"))
RATE = 24000  # Gemini TTS returns 24 kHz, 16-bit, mono PCM

# persona -> (voice name, speaking style)
PERSONAS = {
    "jarvis": (VOICE, STYLE),
    "michael": ("Orus", "deep, confident and firm"),
    "jimmy": ("Puck", "cheerful, energetic and playful"),
    "freddy": ("Umbriel", "friendly, relaxed and easy-going"),
}

_hits = defaultdict(deque)
_day = {"d": "", "n": 0}
_lock = threading.Lock()
_good = {"model": ""}  # remembers the model that worked last


def limited(key):
    """Returns an Arabic message if the user is over the limit, otherwise None."""
    now = time.time()
    today = time.strftime("%Y-%m-%d", time.gmtime(now + 3 * 3600))
    with _lock:
        if _day["d"] != today:
            _day["d"], _day["n"] = today, 0
        if _day["n"] >= DAILY:
            return "وصلنا للحد اليومي للصوت. جرب بكرة إن شاء الله."
        q = _hits[key]
        while q and now - q[0] > WINDOW:
            q.popleft()
        if len(q) >= PER_USER:
            return "الصوت اتطلب كتير في وقت قصير. استنى شوية."
        q.append(now)
        _day["n"] += 1
        if len(_hits) > 5000:
            for k in [k for k, v in _hits.items() if not v]:
                del _hits[k]
    return None


def _pcm_to_wav(pcm):
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm)
    return buf.getvalue()


def _extract(resp):
    for c in (resp.candidates or []):
        content = getattr(c, "content", None)
        for p in ((content.parts if content else None) or []):
            d = getattr(p, "inline_data", None)
            if d and d.data:
                return base64.b64decode(d.data) if isinstance(d.data, str) else d.data
    return None


def _call(client, model, text, voice, style):
    if "3.8" in model:
        # newer request format (voice and style are separate fields)
        return client.models.generate_content(
            model=model,
            contents=[{"role": "user", "parts": [{"text": text, "speech_metadata": {"style": style}}]}],
            config={"response_modalities": ["AUDIO"],
                    "speech_config": {"voice_config": {"voice": voice}}},
        )
    return client.models.generate_content(
        model=model,
        contents="Say in a %s tone: %s" % (style, text),
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)
                )
            ),
        ),
    )


def synth(client, text, persona=None):
    """Returns WAV bytes. Raises RuntimeError if every model fails."""
    voice, style = PERSONAS.get(str(persona), PERSONAS["jarvis"])
    order = list(MODELS)
    if _good["model"] in order:
        order.remove(_good["model"])
        order.insert(0, _good["model"])
    last = ""
    for model in order:
        try:
            pcm = _extract(_call(client, model, text, voice, style))
            if pcm:
                _good["model"] = model
                return _pcm_to_wav(pcm)
            last = "%s: no audio returned" % model
        except Exception as e:
            last = "%s: %s" % (model, str(e)[:200])
    raise RuntimeError(last or "tts failed")
