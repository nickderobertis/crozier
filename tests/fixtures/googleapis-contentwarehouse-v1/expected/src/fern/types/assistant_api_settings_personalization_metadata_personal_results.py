

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsPersonalizationMetadataPersonalResults(enum.StrEnum):
    PERSONALIZATION_FLOW_UNKNOWN = "PERSONALIZATION_FLOW_UNKNOWN"
    PERSONALIZATION_FLOW_DEVICE = "PERSONALIZATION_FLOW_DEVICE"
    PERSONALIZATION_FLOW_TWOOBE = "PERSONALIZATION_FLOW_TWOOBE"
    PERSONALIZATION_FLOW_SLA = "PERSONALIZATION_FLOW_SLA"
    PERSONALIZATION_FLOW_DEVICE_DELEGATED_CUSTODIO = "PERSONALIZATION_FLOW_DEVICE_DELEGATED_CUSTODIO"

    def visit(
        self,
        personalization_flow_unknown: typing.Callable[[], T_Result],
        personalization_flow_device: typing.Callable[[], T_Result],
        personalization_flow_twoobe: typing.Callable[[], T_Result],
        personalization_flow_sla: typing.Callable[[], T_Result],
        personalization_flow_device_delegated_custodio: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsPersonalizationMetadataPersonalResults.PERSONALIZATION_FLOW_UNKNOWN:
            return personalization_flow_unknown()
        if self is AssistantApiSettingsPersonalizationMetadataPersonalResults.PERSONALIZATION_FLOW_DEVICE:
            return personalization_flow_device()
        if self is AssistantApiSettingsPersonalizationMetadataPersonalResults.PERSONALIZATION_FLOW_TWOOBE:
            return personalization_flow_twoobe()
        if self is AssistantApiSettingsPersonalizationMetadataPersonalResults.PERSONALIZATION_FLOW_SLA:
            return personalization_flow_sla()
        if (
            self
            is AssistantApiSettingsPersonalizationMetadataPersonalResults.PERSONALIZATION_FLOW_DEVICE_DELEGATED_CUSTODIO
        ):
            return personalization_flow_device_delegated_custodio()
