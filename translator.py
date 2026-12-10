"""Translation logic: wraps the Google Translate API via deep-translator."""
from deep_translator import GoogleTranslator

AUTO = "auto"


def get_languages() -> dict:
    """Return {language name: code}, e.g. {'english': 'en', ...}."""
    return GoogleTranslator().get_supported_languages(as_dict=True)


def translate_text(text: str, source: str, target: str) -> str:
    """Translate `text` from `source` to `target` (language codes).

    Use source='auto' to auto-detect the input language.
    Raises ValueError for empty input and RuntimeError for API/network errors.
    """
    text = (text or "").strip()
    if not text:
        raise ValueError("Please enter some text to translate.")
    if source == target:
        return text
    try:
        result = GoogleTranslator(source=source, target=target).translate(text)
    except Exception as exc:  # network down, rate limit, text too long, ...
        raise RuntimeError(f"Translation failed: {exc}") from exc
    return result or ""
