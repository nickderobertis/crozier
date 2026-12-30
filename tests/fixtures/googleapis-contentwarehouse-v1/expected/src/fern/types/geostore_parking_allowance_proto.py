

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .geostore_language_tagged_text_proto import GeostoreLanguageTaggedTextProto
from .geostore_parking_allowance_proto_allowance_type import GeostoreParkingAllowanceProtoAllowanceType
from .geostore_parking_allowance_proto_service_type_item import GeostoreParkingAllowanceProtoServiceTypeItem
from .geostore_parking_allowance_proto_vehicle_type import GeostoreParkingAllowanceProtoVehicleType
from .geostore_time_based_rate_proto import GeostoreTimeBasedRateProto


class GeostoreParkingAllowanceProto(UniversalBaseModel):
    """
    Describes the parking allowances for a feature, or the situations and requirements under which one may be permitted to park, such as certain vehicle types, valet parking, and permit parking. Also describes the cost of parking, which may vary based on the time and duration parked. Includes vehicle type, any other conditions for eligibility, and the cost of parking, which may vary based on the time and duration parked. If is_discount is set to true on a given allowance, that allowance represents a discount that can be applied to lower the cost of non-discount allowances specified on feature via parking_provider_feature. In this way, allowances can be 'layered,' i.e. appended, onto each other when denormalizing references via parking_provider_feature.
    """

    allowance_type: typing_extensions.Annotated[
        typing.Optional[GeostoreParkingAllowanceProtoAllowanceType],
        FieldMetadata(alias="allowanceType"),
        pydantic.Field(
            alias="allowanceType",
            description="The type of parking for this allowance. Allowance details only apply to the type of parking specified.",
        ),
    ] = None
    """
    The type of parking for this allowance. Allowance details only apply to the type of parking specified.
    """

    is_discount: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDiscount"),
        pydantic.Field(
            alias="isDiscount",
            description="If true, this allowance represents a discount rather than an individual rate; any rate values specified in this allowance describe a discount to be applied to the non-discount allowances in the ParkingProto.",
        ),
    ] = None
    """
    If true, this allowance represents a discount rather than an individual rate; any rate values specified in this allowance describe a discount to be applied to the non-discount allowances in the ParkingProto.
    """

    min_purchase_for_validation: typing_extensions.Annotated[
        typing.Optional[typing.List["FreebaseTopic"]],
        FieldMetadata(alias="minPurchaseForValidation"),
        pydantic.Field(
            alias="minPurchaseForValidation",
            description="If this rate requires validation, this expresses the minimum purchase required for validation in each applicable currency. Should have an ID of /measurement_unit/money_value and consist of two properties: one with an ID of /measurement_unit/money_value/amount and a float value with the amount, and another with the ID /measurement_unit/money_value/currency and an ID value with the MID of the proper currency (from the /finance/currency type). A value of 0 suggests that no purchase is required. If empty, this suggests that no validation is required for this rate.",
        ),
    ] = None
    """
    If this rate requires validation, this expresses the minimum purchase required for validation in each applicable currency. Should have an ID of /measurement_unit/money_value and consist of two properties: one with an ID of /measurement_unit/money_value/amount and a float value with the amount, and another with the ID /measurement_unit/money_value/currency and an ID value with the MID of the proper currency (from the /finance/currency type). A value of 0 suggests that no purchase is required. If empty, this suggests that no validation is required for this rate.
    """

    permit_type: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreLanguageTaggedTextProto]],
        FieldMetadata(alias="permitType"),
        pydantic.Field(
            alias="permitType",
            description="Any additional details about the permit type; e.g. “Zone A”. In any local languages. Should only be set if allowance_type is PERMIT.",
        ),
    ] = None
    """
    Any additional details about the permit type; e.g. “Zone A”. In any local languages. Should only be set if allowance_type is PERMIT.
    """

    service_type: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreParkingAllowanceProtoServiceTypeItem]],
        FieldMetadata(alias="serviceType"),
        pydantic.Field(
            alias="serviceType",
            description="The types of services that this parking allowance applies to. For instance, some cities have streets that only allow traditional taxis to pick up passengers.",
        ),
    ] = None
    """
    The types of services that this parking allowance applies to. For instance, some cities have streets that only allow traditional taxis to pick up passengers.
    """

    time_based_rate: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreTimeBasedRateProto]],
        FieldMetadata(alias="timeBasedRate"),
        pydantic.Field(
            alias="timeBasedRate",
            description="Describes the rate structures. Each TimeBasedRateProto defines a rate which may apply based on a particular arrival, departure or utilization time; for example, one rate might apply if arriving before 9am, and another might apply regardless of arrival or departure time.",
        ),
    ] = None
    """
    Describes the rate structures. Each TimeBasedRateProto defines a rate which may apply based on a particular arrival, departure or utilization time; for example, one rate might apply if arriving before 9am, and another might apply regardless of arrival or departure time.
    """

    vehicle_type: typing_extensions.Annotated[
        typing.Optional[GeostoreParkingAllowanceProtoVehicleType],
        FieldMetadata(alias="vehicleType"),
        pydantic.Field(
            alias="vehicleType",
            description="Restrictions on which vehicle type(s) the allowance applies to. By default, the allowance applies to any vehicle types.",
        ),
    ] = None
    """
    Restrictions on which vehicle type(s) the allowance applies to. By default, the allowance applies to any vehicle types.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .freebase_nested_struct import FreebaseNestedStruct
from .freebase_property_value import FreebasePropertyValue
from .freebase_topic import FreebaseTopic
from .freebase_value import FreebaseValue

update_forward_refs(
    GeostoreParkingAllowanceProto,
    FreebaseNestedStruct=FreebaseNestedStruct,
    FreebasePropertyValue=FreebasePropertyValue,
    FreebaseTopic=FreebaseTopic,
    FreebaseValue=FreebaseValue,
)
