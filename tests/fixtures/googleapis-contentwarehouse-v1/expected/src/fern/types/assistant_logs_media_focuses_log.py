

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_media_focus_info_log import AssistantLogsMediaFocusInfoLog


class AssistantLogsMediaFocusesLog(UniversalBaseModel):
    """
    Following are the MDA compatible loggings for media focus, default settings and nearby devices.
    """

    dialog_triggered: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="dialogTriggered"), pydantic.Field(alias="dialogTriggered")
    ] = None
    local_media_focus: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaFocusInfoLog],
        FieldMetadata(alias="localMediaFocus"),
        pydantic.Field(alias="localMediaFocus"),
    ] = None
    media_focuses: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsMediaFocusInfoLog]],
        FieldMetadata(alias="mediaFocuses"),
        pydantic.Field(alias="mediaFocuses", description="Deprecated, use nearby_media_focuses instead."),
    ] = None
    """
    Deprecated, use nearby_media_focuses instead.
    """

    nearby_media_focuses: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsMediaFocusInfoLog]],
        FieldMetadata(alias="nearbyMediaFocuses"),
        pydantic.Field(alias="nearbyMediaFocuses", description="MediaFouces found on nearby devices."),
    ] = None
    """
    MediaFouces found on nearby devices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
