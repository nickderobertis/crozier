

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_device_targeting_device_targeting_error import AssistantDeviceTargetingDeviceTargetingError
from .assistant_verticals_homeautomation_proto_device_targeting_output_query_info import (
    AssistantVerticalsHomeautomationProtoDeviceTargetingOutputQueryInfo,
)
from .assistant_verticals_homeautomation_proto_home_automation_device_item import (
    AssistantVerticalsHomeautomationProtoHomeAutomationDeviceItem,
)
from .assistant_verticals_homeautomation_proto_home_automation_meta_data import (
    AssistantVerticalsHomeautomationProtoHomeAutomationMetaData,
)


class AssistantVerticalsHomeautomationProtoHomeAutomationDevice(UniversalBaseModel):
    """
    Next ID: 9
    """

    device_selection_log: typing_extensions.Annotated[
        typing.Optional["AssistantLogsDeviceSelectionLog"],
        FieldMetadata(alias="deviceSelectionLog"),
        pydantic.Field(
            alias="deviceSelectionLog",
            description="the next 3 fields are for Lumos output (DTO) that needs to be propagated to the Fulfilment through the HomeAutomationDevice proto.",
        ),
    ] = None
    """
    the next 3 fields are for Lumos output (DTO) that needs to be propagated to the Fulfilment through the HomeAutomationDevice proto.
    """

    dto_error: typing_extensions.Annotated[
        typing.Optional[AssistantDeviceTargetingDeviceTargetingError],
        FieldMetadata(alias="dtoError"),
        pydantic.Field(alias="dtoError"),
    ] = None
    dto_query_info: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoDeviceTargetingOutputQueryInfo],
        FieldMetadata(alias="dtoQueryInfo"),
        pydantic.Field(alias="dtoQueryInfo", description="This field is from query_info in DTO."),
    ] = None
    """
    This field is from query_info in DTO.
    """

    homeautomation_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoHomeAutomationMetaData],
        FieldMetadata(alias="homeautomationMetadata"),
        pydantic.Field(alias="homeautomationMetadata", description="Device meta data."),
    ] = None
    """
    Device meta data.
    """

    list_: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantVerticalsHomeautomationProtoHomeAutomationDeviceItem]],
        FieldMetadata(alias="list"),
        pydantic.Field(
            alias="list",
            description="list of HomeAutomationDeviceItem. After migration completes, we will mark the above 4 field as deprecated and only use this field.",
        ),
    ] = None
    """
    list of HomeAutomationDeviceItem. After migration completes, we will mark the above 4 field as deprecated and only use this field.
    """

    matched_item_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedItemKey"),
        pydantic.Field(alias="matchedItemKey", description="Corresponding to casse matched_item CustomTypeItem key."),
    ] = None
    """
    Corresponding to casse matched_item CustomTypeItem key.
    """

    matched_item_rawvalue: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchedItemRawvalue"),
        pydantic.Field(alias="matchedItemRawvalue", description="Corresponding to casse Argument raw_value."),
    ] = None
    """
    Corresponding to casse Argument raw_value.
    """

    matched_item_value: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="matchedItemValue"),
        pydantic.Field(
            alias="matchedItemValue", description="Corresponding to casse matched_item CustomTypeItem value."
        ),
    ] = None
    """
    Corresponding to casse matched_item CustomTypeItem value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .assistant_logs_device_selection_log import AssistantLogsDeviceSelectionLog

update_forward_refs(
    AssistantVerticalsHomeautomationProtoHomeAutomationDevice,
    AssistantLogsDeviceSelectionLog=AssistantLogsDeviceSelectionLog,
)
