

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeSessionCreateRequestTurnDetection(UniversalBaseModel):
    """
    Configuration for turn detection. Can be set to `null` to turn off. Server
    VAD means that the model will detect the start and end of speech based on
    audio volume and respond at the end of user speech.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of turn detection, only `server_vad` is currently supported.
    """

    threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    Activation threshold for VAD (0.0 to 1.0), this defaults to 0.5. A 
    higher threshold will require louder audio to activate the model, and 
    thus might perform better in noisy environments.
    """

    prefix_padding_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Amount of audio to include before the VAD detected speech (in 
    milliseconds). Defaults to 300ms.
    """

    silence_duration_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Duration of silence to detect speech stop (in milliseconds). Defaults 
    to 500ms. With shorter values the model will respond more quickly, 
    but may jump in on short pauses from the user.
    """

    create_response: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not to automatically generate a response when VAD is
    enabled. `true` by default.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
