import os
from config import ROOT_DIR, get_tts_voice


# Try to import optional TTS dependencies lazily; if missing, provide a
# placeholder TTS that raises a clear error at runtime when used.
try:
    import soundfile as sf
    from kittentts import KittenTTS as KittenModel

    KITTEN_MODEL = "KittenML/kitten-tts-mini-0.8"
    KITTEN_SAMPLE_RATE = 24000

    class TTS:
        def __init__(self) -> None:
            self._model = KittenModel(KITTEN_MODEL)
            self._voice = get_tts_voice()

        def synthesize(self, text, output_file=os.path.join(ROOT_DIR, ".mp", "audio.wav")):
            audio = self._model.generate(text, voice=self._voice)
            sf.write(output_file, audio, KITTEN_SAMPLE_RATE)
            return output_file

except Exception:
    class TTS:
        def __init__(self) -> None:
            pass

        def synthesize(self, *args, **kwargs):
            raise RuntimeError("TTS backend not available: missing 'soundfile' or 'kittentts' package")
