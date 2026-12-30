

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog
from .assistant_logs_media_focus_info_log_media_focus_state import AssistantLogsMediaFocusInfoLogMediaFocusState


class AssistantLogsMediaFocusInfoLog(UniversalBaseModel):
    """
    The information related to Media Focus. TODO(b/138952173) Deprecate MediaFocusState in logs/proto/majel_gws/media_action_triggering_info.proto and assistant/verticals/media/proto/target_device_info.proto
    """

    current_focus_duration_sec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="currentFocusDurationSec"),
        pydantic.Field(alias="currentFocusDurationSec", description="How long the device is in focus so far"),
    ] = None
    """
    How long the device is in focus so far
    """

    dialog_triggered: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="dialogTriggered"),
        pydantic.Field(
            alias="dialogTriggered", description="TODO(b/134944092) Log MediaFocusDialogTrigger Enum in focus_status."
        ),
    ] = None
    """
    TODO(b/134944092) Log MediaFocusDialogTrigger Enum in focus_status.
    """

    focus_device: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="focusDevice"),
        pydantic.Field(
            alias="focusDevice",
            description="LINT.ThenChange(//depot/google3/logs/proto/majel_gws/media_action_triggering_info.proto) The focus device.",
        ),
    ] = None
    """
    LINT.ThenChange(//depot/google3/logs/proto/majel_gws/media_action_triggering_info.proto) The focus device.
    """

    media_focus_state: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaFocusInfoLogMediaFocusState],
        FieldMetadata(alias="mediaFocusState"),
        pydantic.Field(alias="mediaFocusState", description="The media focus state at the time of the request."),
    ] = None
    """
    The media focus state at the time of the request.
    """

    source_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceDeviceId"),
        pydantic.Field(alias="sourceDeviceId", description="The source device of media focus."),
    ] = None
    """
    The source device of media focus.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
