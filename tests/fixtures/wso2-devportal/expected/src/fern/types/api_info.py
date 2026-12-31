

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .advertise_info import AdvertiseInfo
from .api_business_information import ApiBusinessInformation
from .api_info_additional_properties_item import ApiInfoAdditionalPropertiesItem


class ApiInfo(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    context: typing.Optional[str] = None
    version: typing.Optional[str] = None
    type: typing.Optional[str] = None
    created_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdTime"), pydantic.Field(alias="createdTime")
    ] = None
    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    If the provider value is not given, the user invoking the API will be used as the provider.
    """

    life_cycle_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lifeCycleStatus"), pydantic.Field(alias="lifeCycleStatus")
    ] = None
    thumbnail_uri: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="thumbnailUri"), pydantic.Field(alias="thumbnailUri")
    ] = None
    avg_rating: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="avgRating"),
        pydantic.Field(alias="avgRating", description="Average rating of the API"),
    ] = None
    """
    Average rating of the API
    """

    throttling_policies: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="throttlingPolicies"),
        pydantic.Field(alias="throttlingPolicies", description="List of throttling policies of the API"),
    ] = None
    """
    List of throttling policies of the API
    """

    advertise_info: typing_extensions.Annotated[
        typing.Optional[AdvertiseInfo], FieldMetadata(alias="advertiseInfo"), pydantic.Field(alias="advertiseInfo")
    ] = None
    business_information: typing_extensions.Annotated[
        typing.Optional[ApiBusinessInformation],
        FieldMetadata(alias="businessInformation"),
        pydantic.Field(alias="businessInformation"),
    ] = None
    is_subscription_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSubscriptionAvailable"),
        pydantic.Field(alias="isSubscriptionAvailable"),
    ] = None
    monetization_label: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="monetizationLabel"), pydantic.Field(alias="monetizationLabel")
    ] = None
    gateway_vendor: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gatewayVendor"), pydantic.Field(alias="gatewayVendor")
    ] = None
    additional_properties: typing_extensions.Annotated[
        typing.Optional[typing.List[ApiInfoAdditionalPropertiesItem]],
        FieldMetadata(alias="additionalProperties"),
        pydantic.Field(alias="additionalProperties", description="Custom(user defined) properties of API"),
    ] = None
    """
    Custom(user defined) properties of API
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
