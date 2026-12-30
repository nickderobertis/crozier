

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_duration import AssistantApiDuration


class QualityActionsRingtone(UniversalBaseModel):
    """
    Ringtone information used for the notification of timer and alarm.
    """

    pause_duration: typing_extensions.Annotated[
        typing.Optional[AssistantApiDuration],
        FieldMetadata(alias="pauseDuration"),
        pydantic.Field(alias="pauseDuration", description="The delay between each two sounds."),
    ] = None
    """
    The delay between each two sounds.
    """

    sound_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="soundUrl"),
        pydantic.Field(alias="soundUrl", description="The sound urls will be used to play."),
    ] = None
    """
    The sound urls will be used to play.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
