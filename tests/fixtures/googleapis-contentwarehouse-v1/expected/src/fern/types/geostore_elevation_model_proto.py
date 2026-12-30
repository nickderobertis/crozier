

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostoreElevationModelProto(UniversalBaseModel):
    """
    Represents raster digital elevation model data.
    """

    blend_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="blendOrder"),
        pydantic.Field(
            alias="blendOrder",
            description="Defines the relative order in which terrain data should be rendered. Features with higher blend_order should be blended on top of features with lower blend_order. NOTE: this is backwards from the way BlendRank works in Magrathean.",
        ),
    ] = None
    """
    Defines the relative order in which terrain data should be rendered. Features with higher blend_order should be blended on top of features with lower blend_order. NOTE: this is backwards from the way BlendRank works in Magrathean.
    """

    data_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dataLevel"),
        pydantic.Field(
            alias="dataLevel",
            description="The zoom level at which this data is defined. Level 0 is world level data, and each increase in zoom level corresponds to a factor of 2 increase in scale.",
        ),
    ] = None
    """
    The zoom level at which this data is defined. Level 0 is world level data, and each increase in zoom level corresponds to a factor of 2 increase in scale.
    """

    data_maxlevel: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dataMaxlevel"),
        pydantic.Field(
            alias="dataMaxlevel",
            description="The maximum (finest) level at which this terrain data has sufficient resolution to be displayed.",
        ),
    ] = None
    """
    The maximum (finest) level at which this terrain data has sufficient resolution to be displayed.
    """

    elevation_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="elevationData"),
        pydantic.Field(
            alias="elevationData",
            description="A place to store an elevation data protocol buffer. Currently, this must be a keyhole::AssetTileCompressed (see google3/keyhole/common/proto/magrathean.protodevel).",
        ),
    ] = None
    """
    A place to store an elevation data protocol buffer. Currently, this must be a keyhole::AssetTileCompressed (see google3/keyhole/common/proto/magrathean.protodevel).
    """

    full_child_data_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fullChildDataAvailable"),
        pydantic.Field(
            alias="fullChildDataAvailable",
            description="If true, all of the data contained in this feature is available at the next highest (more detailed) level. If this is true, partial_child_data_available should also be true.",
        ),
    ] = None
    """
    If true, all of the data contained in this feature is available at the next highest (more detailed) level. If this is true, partial_child_data_available should also be true.
    """

    partial_child_data_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="partialChildDataAvailable"),
        pydantic.Field(
            alias="partialChildDataAvailable",
            description="If true, at least part of the data contained in this feature is available at the next highest (more detailed) level.",
        ),
    ] = None
    """
    If true, at least part of the data contained in this feature is available at the next highest (more detailed) level.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
