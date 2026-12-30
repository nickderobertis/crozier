

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tts_request_provider import TtsRequestProvider


class TtsRequest(UniversalBaseModel):
    text: str = pydantic.Field()
    """
    Text to synthesize
    """

    voice: str = pydantic.Field()
    """
    Provider-specific voice identifier. ElevenLabs: voice name or ID. AWS Polly: voice ID (e.g. Joanna, Matthew). Google Cloud: voice name — either full format (e.g. en-US-Neural2-F) or short name for Gemini models (e.g. Achernar, Kore). Deepgram: model name (e.g. aura-2-asteria-en).
    """

    model_id: str = pydantic.Field()
    """
    Provider-specific model/engine. ElevenLabs: model ID. AWS Polly: engine (standard, neural, long-form, generative; default neural). Google Cloud: model name (e.g. gemini-2.5-pro-tts, chirp3-hd).
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Language code (e.g. "en-US", "pl-pl"). Required for Google Gemini TTS voices that use short names (e.g. Achernar). Auto-extracted from full voice names like en-US-Neural2-F.
    """

    prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    Style/tone instruction for promptable voice models (Google Gemini TTS only). E.g. "Read aloud in a warm, welcoming tone."
    """

    volume: int = pydantic.Field()
    """
    Volume adjustment in dB (-8 to 8)
    """

    provider: typing.Optional[TtsRequestProvider] = pydantic.Field(default=None)
    """
    TTS provider: "elevenlabs" (default), "aws", "google", or "deepgram"
    """

    api_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    ElevenLabs: API key override (falls back to ELEVENLABS_API_KEY env var). AWS: optional ACCESS_KEY:SECRET_KEY override (falls back to default AWS credential chain). Google Cloud: optional API key override (falls back to Application Default Credentials). Deepgram: API key override (falls back to DEEPGRAM_API_KEY env var).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
