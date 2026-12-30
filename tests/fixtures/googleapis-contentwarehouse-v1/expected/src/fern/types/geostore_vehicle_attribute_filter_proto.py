

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_count_comparison_proto import GeostoreCountComparisonProto
from .geostore_dimension_comparison_proto import GeostoreDimensionComparisonProto
from .geostore_vehicle_attribute_filter_proto_hazardous_goods_item import (
    GeostoreVehicleAttributeFilterProtoHazardousGoodsItem,
)
from .geostore_weight_comparison_proto import GeostoreWeightComparisonProto


class GeostoreVehicleAttributeFilterProto(UniversalBaseModel):
    """
    A set of vehicle attribute conditionals (ex: weight >= 20T && num_trailers = 2) used to define a slice of all possible vehicles. This can be useful for filtering one or more vehicles by a predicate.
    """

    axle_count: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreCountComparisonProto]],
        FieldMetadata(alias="axleCount"),
        pydantic.Field(
            alias="axleCount",
            description='A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "count < 4" AND "count >= 2" means "2 <= count < 4").',
        ),
    ] = None
    """
    A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "count < 4" AND "count >= 2" means "2 <= count < 4").
    """

    has_trailer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasTrailer"),
        pydantic.Field(
            alias="hasTrailer", description="Whether the applied vehicle types have a trailer attached to them."
        ),
    ] = None
    """
    Whether the applied vehicle types have a trailer attached to them.
    """

    hazardous_goods: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreVehicleAttributeFilterProtoHazardousGoodsItem]],
        FieldMetadata(alias="hazardousGoods"),
        pydantic.Field(
            alias="hazardousGoods",
            description="List of prohibited hazardous goods for a vehicle to carry. A repeated value here is treated as an OR operation, meaning that they may not carry ANY of the goods listed.",
        ),
    ] = None
    """
    List of prohibited hazardous goods for a vehicle to carry. A repeated value here is treated as an OR operation, meaning that they may not carry ANY of the goods listed.
    """

    num_trailers: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreCountComparisonProto]],
        FieldMetadata(alias="numTrailers"),
        pydantic.Field(
            alias="numTrailers",
            description='A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "count <= 4" AND "count > 2" means "2 < count <= 4").',
        ),
    ] = None
    """
    A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "count <= 4" AND "count > 2" means "2 < count <= 4").
    """

    trailer_length: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreDimensionComparisonProto]],
        FieldMetadata(alias="trailerLength"),
        pydantic.Field(
            alias="trailerLength",
            description='A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "length <= 53ft" AND "length > 48ft" means "48ft < length <= 53ft").',
        ),
    ] = None
    """
    A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "length <= 53ft" AND "length > 48ft" means "48ft < length <= 53ft").
    """

    vehicle_height: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreDimensionComparisonProto]],
        FieldMetadata(alias="vehicleHeight"),
        pydantic.Field(
            alias="vehicleHeight",
            description='A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "height > 3m" AND "height <= 5m" means "3m < height <= 5m").',
        ),
    ] = None
    """
    A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "height > 3m" AND "height <= 5m" means "3m < height <= 5m").
    """

    vehicle_length: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreDimensionComparisonProto]],
        FieldMetadata(alias="vehicleLength"),
        pydantic.Field(
            alias="vehicleLength",
            description='A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "length <= 40m" AND "length > 35m" means "35m < length <= 40m").',
        ),
    ] = None
    """
    A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "length <= 40m" AND "length > 35m" means "35m < length <= 40m").
    """

    vehicle_weight: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreWeightComparisonProto]],
        FieldMetadata(alias="vehicleWeight"),
        pydantic.Field(
            alias="vehicleWeight",
            description='A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "weight < 8T" AND "weight >= 3T" means "3T <= weight < 8T").',
        ),
    ] = None
    """
    A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "weight < 8T" AND "weight >= 3T" means "3T <= weight < 8T").
    """

    vehicle_width: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreDimensionComparisonProto]],
        FieldMetadata(alias="vehicleWidth"),
        pydantic.Field(
            alias="vehicleWidth",
            description='A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "width < 4m" AND "width >= 2m" means "2m <= width < 4m").',
        ),
    ] = None
    """
    A repeated value here is treated as an AND operation. This allows for ranges to be represented by two values (ex: "width < 4m" AND "width >= 2m" means "2m <= width < 4m").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
