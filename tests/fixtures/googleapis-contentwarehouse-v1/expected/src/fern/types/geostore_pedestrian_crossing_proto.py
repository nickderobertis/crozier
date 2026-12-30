

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_pedestrian_crossing_proto_crossing_type import GeostorePedestrianCrossingProtoCrossingType
from .geostore_restriction_proto import GeostoreRestrictionProto


class GeostorePedestrianCrossingProto(UniversalBaseModel):
    """
    A crossing describes a path from the end point of a segment to the start point of its sibling. Each individual crossing should uniquely represent a physically distinct crossing in the real world. Pedestrian crossings are bidirectional. This proto represents "simple" crossings. More complicated crossings (such as the diagonal crosswalk at Shibuya Station in Tokyo) will be represented using a separate pedestrian network. Example 1: Standard four way crossing. Assume each road (A/B/C) has a crosswalk (denoted by a '-') right before intersection X. Assume crossing at D is prohibited (denoted by a '%'). Assume "prime" roads (A',B',...) are OUT segments relative to X. A\\\\A' B//B' \\\\ // \\\\ // - - X - % // \\\\ // \\\\ C'//C D'\\\\D * A CROSSABLE PedestrianCrossing should be added to A, B and C. * An UNCROSSABLE PedestrianCrossing should be added to D. Example 2: Simple intersection with one crossing. Assume intersection X was added to accommodate the crosswalk (through X, denoted by '-'). Assume "prime" roads (A',B',...) are OUT segments relative to X. A\\\\A' \\\\ \\\\ -X- \\\\ \\\\ B'\\\\B * A CROSSABLE PedestrianCrossing must be added to either A or B, but not both because each real-world crossing should be represented exactly once. Duplicative crossings may be arbitrarily removed.
    """

    angle_degrees: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="angleDegrees"),
        pydantic.Field(
            alias="angleDegrees",
            description="This value specifies the angle of the crosswalk. Zero degrees represents a crosswalk perpendicular to the direction of travel, towards the right side of the segment. The crosswalk angle, winds clockwise. Range [-90, 90]. The following crosswalk would have a 15 degree angle: / / <--/-------------------------------- / /",
        ),
    ] = None
    """
    This value specifies the angle of the crosswalk. Zero degrees represents a crosswalk perpendicular to the direction of travel, towards the right side of the segment. The crosswalk angle, winds clockwise. Range [-90, 90]. The following crosswalk would have a 15 degree angle: / / <--/-------------------------------- / /
    """

    cross_anywhere: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="crossAnywhere"),
        pydantic.Field(
            alias="crossAnywhere",
            description="This value enables crossing anywhere (not just at the segment’s endpoint), typically used on long, low-traffic residential streets. This attribute is only respected for trivial segment -> sibling routes. All other routes can cross at a MapFacts intersection.",
        ),
    ] = None
    """
    This value enables crossing anywhere (not just at the segment’s endpoint), typically used on long, low-traffic residential streets. This attribute is only respected for trivial segment -> sibling routes. All other routes can cross at a MapFacts intersection.
    """

    crossing_type: typing_extensions.Annotated[
        typing.Optional[GeostorePedestrianCrossingProtoCrossingType],
        FieldMetadata(alias="crossingType"),
        pydantic.Field(
            alias="crossingType",
            description="Crossing type is used as a restriction and can also be used for rendering.",
        ),
    ] = None
    """
    Crossing type is used as a restriction and can also be used for rendering.
    """

    offset: typing.Optional[float] = pydantic.Field(default=None)
    """
    The crossing offset defines a fraction between the distance from the segment endpoint to the centerline of the crosswalk and the length of the segment. For example, the segment length is 20 meters and the distance from segment end to center of crosswalk is 2 meters, the value of offset will be 0.1.
    """

    restriction: typing.Optional[typing.List[GeostoreRestrictionProto]] = pydantic.Field(default=None)
    """
    Restrictions for this crossing (such as constructions on the crosswalk). They must not have subpath or travel_mode.
    """

    width: typing.Optional[float] = pydantic.Field(default=None)
    """
    This value defines the full width of the crossing in the direction perpendicular to the direction which pedestrians walk on the crossing (in meters). The crossing is allowed to "spill" into the next segment (0.5 * width can be greater than the offset). Cannot be a negative value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
