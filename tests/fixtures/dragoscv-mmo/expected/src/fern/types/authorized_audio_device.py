

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .authorized_audio_device_direction import AuthorizedAudioDeviceDirection


class AuthorizedAudioDevice(UniversalBaseModel):
    name: str
    direction: AuthorizedAudioDeviceDirection
    backend: str
    preferred_sample_rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="preferredSampleRate"), pydantic.Field(alias="preferredSampleRate")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
