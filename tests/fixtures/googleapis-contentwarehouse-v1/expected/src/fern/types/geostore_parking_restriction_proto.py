

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_parking_restriction_proto_restriction_type import GeostoreParkingRestrictionProtoRestrictionType
from .geostore_parking_restriction_proto_service_type_item import GeostoreParkingRestrictionProtoServiceTypeItem
from .geostore_parking_restriction_proto_vehicle_type_item import GeostoreParkingRestrictionProtoVehicleTypeItem
from .geostore_time_schedule_proto import GeostoreTimeScheduleProto


class GeostoreParkingRestrictionProto(UniversalBaseModel):
    """
    Expresses a parking restriction on a road; i.e. times at which parking on the road is prohibited.
    """

    restricted_hours: typing_extensions.Annotated[
        typing.Optional[GeostoreTimeScheduleProto],
        FieldMetadata(alias="restrictedHours"),
        pydantic.Field(alias="restrictedHours", description="Times at which parking is prohibited."),
    ] = None
    """
    Times at which parking is prohibited.
    """

    restriction_type: typing_extensions.Annotated[
        typing.Optional[GeostoreParkingRestrictionProtoRestrictionType],
        FieldMetadata(alias="restrictionType"),
        pydantic.Field(
            alias="restrictionType", description="clang-format on The type of restriction that applies at this time."
        ),
    ] = None
    """
    clang-format on The type of restriction that applies at this time.
    """

    service_type: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreParkingRestrictionProtoServiceTypeItem]],
        FieldMetadata(alias="serviceType"),
        pydantic.Field(
            alias="serviceType",
            description="The types of services that this parking restriction applies to. We expect most parking restrictions to apply to all services, but some airports have specific rideshare parking or taxi parking zones.",
        ),
    ] = None
    """
    The types of services that this parking restriction applies to. We expect most parking restrictions to apply to all services, but some airports have specific rideshare parking or taxi parking zones.
    """

    vehicle_type: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreParkingRestrictionProtoVehicleTypeItem]],
        FieldMetadata(alias="vehicleType"),
        pydantic.Field(
            alias="vehicleType",
            description="The types of vehicles that this parking restriction applies to. For instance, some streets may allow motorcycles to park but not automobiles or trucks.",
        ),
    ] = None
    """
    The types of vehicles that this parking restriction applies to. For instance, some streets may allow motorcycles to park but not automobiles or trucks.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
