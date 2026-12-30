

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_ambiguous_target_device_log import AssistantLogsAmbiguousTargetDeviceLog
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog
from .assistant_logs_device_selection_result_log_device_targeting_error_type import (
    AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType,
)
from .assistant_logs_device_selection_result_log_media_focus_selection_error_type import (
    AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType,
)
from .assistant_logs_low_confidence_target_device_log import AssistantLogsLowConfidenceTargetDeviceLog
from .assistant_logs_lumos_processor_info import AssistantLogsLumosProcessorInfo
from .assistant_logs_media_device_selection_decision_summary import AssistantLogsMediaDeviceSelectionDecisionSummary
from .assistant_logs_target_device_log import AssistantLogsTargetDeviceLog


class AssistantLogsDeviceSelectionResultLog(UniversalBaseModel):
    """
    Log the selection result. Next ID: 11
    """

    ambiguous_target_devices: typing_extensions.Annotated[
        typing.Optional[AssistantLogsAmbiguousTargetDeviceLog],
        FieldMetadata(alias="ambiguousTargetDevices"),
        pydantic.Field(alias="ambiguousTargetDevices", description="Deprecated, please use qualified_devices."),
    ] = None
    """
    Deprecated, please use qualified_devices.
    """

    device_selection_decision_summary: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaDeviceSelectionDecisionSummary],
        FieldMetadata(alias="deviceSelectionDecisionSummary"),
        pydantic.Field(alias="deviceSelectionDecisionSummary"),
    ] = None
    device_targeting_error_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType],
        FieldMetadata(alias="deviceTargetingErrorType"),
        pydantic.Field(alias="deviceTargetingErrorType"),
    ] = None
    final_lumos_stage: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="finalLumosStage"),
        pydantic.Field(
            alias="finalLumosStage",
            description="The class name for the final filter/promoter used by Lumos for device targeting. This filter or promoter runs for all users, and contains no data specific to the individual user.",
        ),
    ] = None
    """
    The class name for the final filter/promoter used by Lumos for device targeting. This filter or promoter runs for all users, and contains no data specific to the individual user.
    """

    low_confidence_target_device: typing_extensions.Annotated[
        typing.Optional[AssistantLogsLowConfidenceTargetDeviceLog],
        FieldMetadata(alias="lowConfidenceTargetDevice"),
        pydantic.Field(
            alias="lowConfidenceTargetDevice",
            description="////////////////////////////////////////////////////////////////////////// Ambiguous Results: the library failed to select the final target device(s) but it narrows down to a set of devices which are all valid target device candidates. The client needs to do further disambiguation, e.g., giving a dialog or having customized logic. The low confidence target device means the library falied to select the target device but it picked two devices for the client to do disambiguation.",
        ),
    ] = None
    """
    ////////////////////////////////////////////////////////////////////////// Ambiguous Results: the library failed to select the final target device(s) but it narrows down to a set of devices which are all valid target device candidates. The client needs to do further disambiguation, e.g., giving a dialog or having customized logic. The low confidence target device means the library falied to select the target device but it picked two devices for the client to do disambiguation.
    """

    media_focus_selection_error_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType],
        FieldMetadata(alias="mediaFocusSelectionErrorType"),
        pydantic.Field(
            alias="mediaFocusSelectionErrorType",
            description="////////////////////////////////////////////////////////////////////////// This field log the error while selecting target device in media_focus_selector.",
        ),
    ] = None
    """
    ////////////////////////////////////////////////////////////////////////// This field log the error while selecting target device in media_focus_selector.
    """

    processor_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsLumosProcessorInfo]],
        FieldMetadata(alias="processorInfo"),
        pydantic.Field(
            alias="processorInfo",
            description="The log for each stage of Lumos, showing the number of eliminated devices from each processor.",
        ),
    ] = None
    """
    The log for each stage of Lumos, showing the number of eliminated devices from each processor.
    """

    qualified_devices: typing_extensions.Annotated[
        typing.Optional[AssistantLogsAmbiguousTargetDeviceLog],
        FieldMetadata(alias="qualifiedDevices"),
        pydantic.Field(
            alias="qualifiedDevices",
            description="We will apply several filters and dialogs to select a target device if media_focus_selector fail to select one. This field should log the devices left after each filter or dialog. It also log the detailed info of the final target device.",
        ),
    ] = None
    """
    We will apply several filters and dialogs to select a target device if media_focus_selector fail to select one. This field should log the devices left after each filter or dialog. It also log the detailed info of the final target device.
    """

    single_target_device: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="singleTargetDevice"),
        pydantic.Field(
            alias="singleTargetDevice",
            description="////////////////////////////////////////////////////////////////////////// Unambiguous Results: the library successfully selected the final target device(s) and no further disambiguation is needed. Deprecated, please use target_device.",
        ),
    ] = None
    """
    ////////////////////////////////////////////////////////////////////////// Unambiguous Results: the library successfully selected the final target device(s) and no further disambiguation is needed. Deprecated, please use target_device.
    """

    target_device: typing_extensions.Annotated[
        typing.Optional[AssistantLogsTargetDeviceLog],
        FieldMetadata(alias="targetDevice"),
        pydantic.Field(alias="targetDevice"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
