

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiImmersiveCanvasSupport(UniversalBaseModel):
    confirmation_message_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="confirmationMessageSupported"),
        pydantic.Field(
            alias="confirmationMessageSupported",
            description="Whether the client supports confirmation messages in Immersive Canvas actions.",
        ),
    ] = None
    """
    Whether the client supports confirmation messages in Immersive Canvas actions.
    """

    pause_signal_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="pauseSignalSupported"),
        pydantic.Field(
            alias="pauseSignalSupported",
            description="Whether the client support canvas pause signal. If true, the Assistant Server will send a signal when canvas transitioning to pause mode.",
        ),
    ] = None
    """
    Whether the client support canvas pause signal. If true, the Assistant Server will send a signal when canvas transitioning to pause mode.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
