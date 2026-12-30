

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_media_device_selection_decision_summary_device_selection_preference_used import (
    AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed,
)
from .assistant_logs_media_device_selection_decision_summary_device_selection_reason import (
    AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason,
)
from .assistant_logs_media_device_selection_decision_summary_misc_selection_signal_item import (
    AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem,
)


class AssistantLogsMediaDeviceSelectionDecisionSummary(UniversalBaseModel):
    """
    A summary of the reasons that we chose a certain target device.
    """

    device_selection_preference_used: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed],
        FieldMetadata(alias="deviceSelectionPreferenceUsed"),
        pydantic.Field(alias="deviceSelectionPreferenceUsed"),
    ] = None
    device_selection_reason: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason],
        FieldMetadata(alias="deviceSelectionReason"),
        pydantic.Field(alias="deviceSelectionReason"),
    ] = None
    misc_selection_signal: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem]],
        FieldMetadata(alias="miscSelectionSignal"),
        pydantic.Field(alias="miscSelectionSignal"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
