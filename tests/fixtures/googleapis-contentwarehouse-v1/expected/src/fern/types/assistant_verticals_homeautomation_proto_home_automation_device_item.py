

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_home_automation_meta_data import (
    AssistantVerticalsHomeautomationProtoHomeAutomationMetaData,
)


class AssistantVerticalsHomeautomationProtoHomeAutomationDeviceItem(UniversalBaseModel):
    homeautomation_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoHomeAutomationMetaData],
        FieldMetadata(alias="homeautomationMetadata"),
        pydantic.Field(alias="homeautomationMetadata", description="Device meta data."),
    ] = None
    """
    Device meta data.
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


update_forward_refs(AssistantVerticalsHomeautomationProtoHomeAutomationDeviceItem)
