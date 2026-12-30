

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_device_contact_extra_metadata_attributes_item import (
    AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadataAttributesItem,
)
from .social_graph_api_proto_usage_info import SocialGraphApiProtoUsageInfo


class AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadata(UniversalBaseModel):
    """
    Extra metadata for an aggregated or raw device contact.
    """

    attributes: typing.Optional[
        typing.List[AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadataAttributesItem]
    ] = pydantic.Field(default=None)
    """
    Attributes for this device contact.
    """

    usage_info: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialGraphApiProtoUsageInfo]],
        FieldMetadata(alias="usageInfo"),
        pydantic.Field(alias="usageInfo", description="Usage info for this device contact."),
    ] = None
    """
    Usage info for this device contact.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
