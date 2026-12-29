

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stt_request_provider import SttRequestProvider


class SttRequest(UniversalBaseModel):
    language: str = pydantic.Field()
    """
    Language code (e.g. "en", "es")
    """

    partial: bool = pydantic.Field()
    """
    Emit partial (non-final) transcripts
    """

    provider: typing.Optional[SttRequestProvider] = pydantic.Field(default=None)
    """
    STT provider: "elevenlabs" (default), "deepgram" (/v1/listen), "deepgram_flux" (/v2/listen, conversational turn detection), "azure" or "speechmatics"
    """

    api_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    API key override (falls back to ELEVENLABS_API_KEY, DEEPGRAM_API_KEY, AZURE_SPEECH_KEY or SPEECHMATICS_API_KEY env var depending on provider)
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provider-specific model. Deepgram: default "nova-3". Deepgram Flux: "flux-general-en" (default) or "flux-general-multi". Speechmatics: "standard" (default) or "enhanced".
    """

    keyterms: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Terms to boost recognition of (Deepgram, Deepgram Flux, and Speechmatics — where they become additional_vocab).
    """

    endpointing: typing.Optional[int] = pydantic.Field(default=None)
    """
    Deepgram: milliseconds of silence before a segment is finalized; 0 disables endpointing. Speechmatics: maps to max_delay, clamped to 700-4000 ms; 0 leaves the provider default.
    """

    utterance_end_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Deepgram: milliseconds of silence after which an stt.turn event with event=utterance_end is emitted. Deepgram requires interim results for this, which are requested automatically and still suppressed unless partial is true. Speechmatics: milliseconds of silence that close a turn and emit an stt.turn event with event=end_of_turn — default 600, capped at 2000, and 0 disables turn detection.
    """

    eager_eot_threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    Deepgram Flux only: end-of-turn confidence that fires an eager_end_of_turn stt.turn event, enabling speculative generation. Must be between 0.3 and 0.9. When unset, no eager_end_of_turn or turn_resumed events are emitted at all.
    """

    eot_threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    Deepgram Flux only: end-of-turn confidence required to close a turn. Deepgram default 0.7.
    """

    eot_timeout_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Deepgram Flux only: milliseconds of silence after which a turn is closed regardless of confidence. Deepgram default 5000.
    """

    language_hints: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Deepgram Flux only: candidate language codes for the "flux-general-multi" model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
