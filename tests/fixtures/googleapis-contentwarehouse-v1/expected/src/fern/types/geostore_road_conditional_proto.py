

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_road_conditional_proto_vehicle_type_item import GeostoreRoadConditionalProtoVehicleTypeItem
from .geostore_time_schedule_proto import GeostoreTimeScheduleProto
from .geostore_vehicle_attribute_filter_proto import GeostoreVehicleAttributeFilterProto


class GeostoreRoadConditionalProto(UniversalBaseModel):
    """
    A RoadConditionalProto defines conditions that affect when the road traversal information is applicable.
    """

    time_schedule: typing_extensions.Annotated[
        typing.Optional[GeostoreTimeScheduleProto],
        FieldMetadata(alias="timeSchedule"),
        pydantic.Field(
            alias="timeSchedule",
            description="Specifies what times the information is applicable. This can be specific times (3-5 PM) or days of the week (Mon - Fri), as well as more general times like school hours, dusk to dawn, etc. If no value is set, the restriction is applicable at all times.",
        ),
    ] = None
    """
    Specifies what times the information is applicable. This can be specific times (3-5 PM) or days of the week (Mon - Fri), as well as more general times like school hours, dusk to dawn, etc. If no value is set, the restriction is applicable at all times.
    """

    vehicle_attribute: typing_extensions.Annotated[
        typing.Optional[GeostoreVehicleAttributeFilterProto],
        FieldMetadata(alias="vehicleAttribute"),
        pydantic.Field(
            alias="vehicleAttribute", description="Additional attributes that apply to the applied vehicle types."
        ),
    ] = None
    """
    Additional attributes that apply to the applied vehicle types.
    """

    vehicle_type: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreRoadConditionalProtoVehicleTypeItem]],
        FieldMetadata(alias="vehicleType"),
        pydantic.Field(alias="vehicleType", description="Restrictions applying to specific types of vehicles."),
    ] = None
    """
    Restrictions applying to specific types of vehicles.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
