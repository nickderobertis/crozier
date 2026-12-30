

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_curve_connection_proto import GeostoreCurveConnectionProto
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_polygon_proto import GeostorePolygonProto


class GeostoreSweepProto(UniversalBaseModel):
    """
    This protocol buffer represents the 2D polygon connecting two segments at an intersection. Collectively, sweep polygons represent intersections for real road width rendering. Notes: - Sweeps represent geometry between the *end* of one segment and the *end* of the other segment (modulo retraction values). - Sweeps are strongly referenced, meaning geometry is stored on both segments involved in the sweep. For example, in the diagram below, the sweep between A and B would be stored on both segment A and segment B. | B | v --A--> - Sweeps are not strictly stored on adjacent segments. Disconnected segments (e.g., segments separated by an intersection group) may also contain sweeps.
    """

    other_segment_feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="otherSegmentFeatureId"),
        pydantic.Field(
            alias="otherSegmentFeatureId",
            description="The segment feature connected to this segment via the sweep geometry.",
        ),
    ] = None
    """
    The segment feature connected to this segment via the sweep geometry.
    """

    polygon: typing.Optional[GeostorePolygonProto] = pydantic.Field(default=None)
    """
    Polygonal geometry representing the area between this segment and the other segment.
    """

    sweep_curve: typing_extensions.Annotated[
        typing.Optional[GeostoreCurveConnectionProto],
        FieldMetadata(alias="sweepCurve"),
        pydantic.Field(
            alias="sweepCurve",
            description="Describes parameters for generating the edge of this sweep that starts at edge_follows_segment_end_fraction. The other side of the sweep should be described on the sweep present on the sibling pair.",
        ),
    ] = None
    """
    Describes parameters for generating the edge of this sweep that starts at edge_follows_segment_end_fraction. The other side of the sweep should be described on the sweep present on the sibling pair.
    """

    sweep_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sweepToken"),
        pydantic.Field(
            alias="sweepToken",
            description="A token that can be used to identify the version of the data about this sweep.",
        ),
    ] = None
    """
    A token that can be used to identify the version of the data about this sweep.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
