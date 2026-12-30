

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .voice_health_engines import VoiceHealthEngines


class VoiceHealth(UniversalBaseModel):
    engines: VoiceHealthEngines
    languages: typing.List[str]
    romanian_fallback: typing_extensions.Annotated[
        str, FieldMetadata(alias="romanianFallback"), pydantic.Field(alias="romanianFallback")
    ]
    sidecar_ready: typing_extensions.Annotated[
        bool, FieldMetadata(alias="sidecarReady"), pydantic.Field(alias="sidecarReady")
    ]
    pending_jobs: typing_extensions.Annotated[
        int, FieldMetadata(alias="pendingJobs"), pydantic.Field(alias="pendingJobs")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
