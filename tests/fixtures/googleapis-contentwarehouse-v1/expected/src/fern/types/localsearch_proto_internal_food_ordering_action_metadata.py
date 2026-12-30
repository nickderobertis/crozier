

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .localsearch_proto_internal_food_ordering_action_metadata_action_type import (
    LocalsearchProtoInternalFoodOrderingActionMetadataActionType,
)
from .localsearch_proto_internal_food_ordering_action_metadata_service_info import (
    LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfo,
)
from .localsearch_proto_internal_food_ordering_action_metadata_supported_service_type import (
    LocalsearchProtoInternalFoodOrderingActionMetadataSupportedServiceType,
)
from .localsearch_proto_internal_food_ordering_action_metadata_unavailability_reason import (
    LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason,
)


class LocalsearchProtoInternalFoodOrderingActionMetadata(UniversalBaseModel):
    """
    * Proto representing the metadata associated with food ordering internal action. Next ID: 13
    """

    action_type: typing_extensions.Annotated[
        typing.Optional[LocalsearchProtoInternalFoodOrderingActionMetadataActionType],
        FieldMetadata(alias="actionType"),
        pydantic.Field(alias="actionType", description="The action type of this action metadata."),
    ] = None
    """
    The action type of this action metadata.
    """

    has_primarily_food_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPrimarilyFoodIntent"),
        pydantic.Field(
            alias="hasPrimarilyFoodIntent",
            description="If true, it indicates that the merchant has a primarily food intent. This field will only be set when enable_food_gcid_strict_check in FoodOrderingRestrictionProto is true, see go/togo-unified:overlapping-for-le. See go/togo-unified-gcid for how this is calculated.",
        ),
    ] = None
    """
    If true, it indicates that the merchant has a primarily food intent. This field will only be set when enable_food_gcid_strict_check in FoodOrderingRestrictionProto is true, see go/togo-unified:overlapping-for-le. See go/togo-unified-gcid for how this is calculated.
    """

    is_out_of_operational_hours: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOutOfOperationalHours"),
        pydantic.Field(
            alias="isOutOfOperationalHours",
            description="If set, indicates that the food ordering service is out of operational hours. This could only be populated if the request explicitly asks for ignore_operational_hours in request (universalsearch/rpc/geo/food_ordering_restriction.proto). Design doc: go/fo-persistent-v1.",
        ),
    ] = None
    """
    If set, indicates that the food ordering service is out of operational hours. This could only be populated if the request explicitly asks for ignore_operational_hours in request (universalsearch/rpc/geo/food_ordering_restriction.proto). Design doc: go/fo-persistent-v1.
    """

    is_whitelisted_external_restaurant: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isWhitelistedExternalRestaurant"),
        pydantic.Field(
            alias="isWhitelistedExternalRestaurant",
            description="When true, indicates that this is a whitelisted restaurant from a first party (but non FO) partner, i.e. a merchant from the orderig app, who is Google owned first party food ordering platform. Design doc: go/onboard-mavn-to-fo. Tracking bug: b/150331855",
        ),
    ] = None
    """
    When true, indicates that this is a whitelisted restaurant from a first party (but non FO) partner, i.e. a merchant from the orderig app, who is Google owned first party food ordering platform. Design doc: go/onboard-mavn-to-fo. Tracking bug: b/150331855
    """

    next_opening_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextOpeningTime"),
        pydantic.Field(
            alias="nextOpeningTime",
            description="Next opening time when the food ordering service will be available. This is only present if the unavailability reason is OUT_OF_OPERATIONAL_HOURS.",
        ),
    ] = None
    """
    Next opening time when the food ordering service will be available. This is only present if the unavailability reason is OUT_OF_OPERATIONAL_HOURS.
    """

    only_order_ahead_services_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="onlyOrderAheadServicesAvailable"),
        pydantic.Field(
            alias="onlyOrderAheadServicesAvailable",
            description="Indicates whether only order ahead services are available. Order ahead services allow only to place order for future and ASAP order can not be placed via them.",
        ),
    ] = None
    """
    Indicates whether only order ahead services are available. Order ahead services allow only to place order for future and ASAP order can not be placed via them.
    """

    service_info: typing_extensions.Annotated[
        typing.Optional[typing.List[LocalsearchProtoInternalFoodOrderingActionMetadataServiceInfo]],
        FieldMetadata(alias="serviceInfo"),
        pydantic.Field(
            alias="serviceInfo",
            description="Aggregated service information by service type. Each service type would only have one ServiceInfo. Optional.",
        ),
    ] = None
    """
    Aggregated service information by service type. Each service type would only have one ServiceInfo. Optional.
    """

    supported_service_type: typing_extensions.Annotated[
        typing.Optional[LocalsearchProtoInternalFoodOrderingActionMetadataSupportedServiceType],
        FieldMetadata(alias="supportedServiceType"),
        pydantic.Field(alias="supportedServiceType", description="Food ordering service type."),
    ] = None
    """
    Food ordering service type.
    """

    unavailability_reason: typing_extensions.Annotated[
        typing.Optional[LocalsearchProtoInternalFoodOrderingActionMetadataUnavailabilityReason],
        FieldMetadata(alias="unavailabilityReason"),
        pydantic.Field(
            alias="unavailabilityReason",
            description="Reason for unavailability of internal food ordering action. This is only present when FOPA is unavailable for a particular restaurant. When this is set, all other fields in this proto will not be populated. Note(fo-search): If there are log only partners and this particular restaurant is only supported because of log only partners, this field will not be set to NOT_INTEGRATED_WITH_FOPA.",
        ),
    ] = None
    """
    Reason for unavailability of internal food ordering action. This is only present when FOPA is unavailable for a particular restaurant. When this is set, all other fields in this proto will not be populated. Note(fo-search): If there are log only partners and this particular restaurant is only supported because of log only partners, this field will not be set to NOT_INTEGRATED_WITH_FOPA.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
