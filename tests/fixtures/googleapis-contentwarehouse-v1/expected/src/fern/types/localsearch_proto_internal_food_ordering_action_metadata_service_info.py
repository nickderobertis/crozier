

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_money import GoogleTypeMoney
from .localsearch_proto_internal_food_ordering_action_metadata_available_partner_info import (
    LocalsearchProtoInternalFoodOrderingActionMetadataAvailablePartnerInfo,
)
from .localsearch_proto_internal_food_ordering_action_metadata_service_info_service_type import (
    LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfoServiceType,
)


class LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfo(UniversalBaseModel):
    available_partner_info: typing_extensions.Annotated[
        typing.Optional[typing.List[LocalsearchProtoInternalFoodOrderingActionMetadataAvailablePartnerInfo]],
        FieldMetadata(alias="availablePartnerInfo"),
        pydantic.Field(
            alias="availablePartnerInfo",
            description="Information about Food Ordering partner, which is used for whitelisting the partner in Food Ordering entry points such as Placesheet.",
        ),
    ] = None
    """
    Information about Food Ordering partner, which is used for whitelisting the partner in Food Ordering entry points such as Placesheet.
    """

    max_wait_time_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maxWaitTimeSec"),
        pydantic.Field(alias="maxWaitTimeSec", description="Maximum max_wait_time in second."),
    ] = None
    """
    Maximum max_wait_time in second.
    """

    min_delivery_fee: typing_extensions.Annotated[
        typing.Optional[GoogleTypeMoney],
        FieldMetadata(alias="minDeliveryFee"),
        pydantic.Field(
            alias="minDeliveryFee", description="Only present for delivery case, service fee is not included."
        ),
    ] = None
    """
    Only present for delivery case, service fee is not included.
    """

    min_wait_time_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="minWaitTimeSec"),
        pydantic.Field(alias="minWaitTimeSec", description="Minimum min_wait_time in second."),
    ] = None
    """
    Minimum min_wait_time in second.
    """

    service_type: typing_extensions.Annotated[
        typing.Optional[LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfoServiceType],
        FieldMetadata(alias="serviceType"),
        pydantic.Field(
            alias="serviceType",
            description="Food ordering service type. Please note that only ServiceType.PICKUP and ServiceType.DELIVERY are valid values for this field.",
        ),
    ] = None
    """
    Food ordering service type. Please note that only ServiceType.PICKUP and ServiceType.DELIVERY are valid values for this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
