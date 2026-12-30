

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .voice_engine import VoiceEngine


class VoiceRenderResult(UniversalBaseModel):
    render_id: typing_extensions.Annotated[str, FieldMetadata(alias="renderId"), pydantic.Field(alias="renderId")]
    duration_sec: typing_extensions.Annotated[
        float, FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ]
    sample_rate: typing_extensions.Annotated[int, FieldMetadata(alias="sampleRate"), pydantic.Field(alias="sampleRate")]
    engine: VoiceEngine
    language: typing.Optional[str] = None
    stream_url: typing_extensions.Annotated[str, FieldMetadata(alias="streamUrl"), pydantic.Field(alias="streamUrl")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
