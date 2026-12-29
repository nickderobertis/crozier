

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_intersection_group_proto_group_type import GeostoreIntersectionGroupProtoGroupType


class GeostoreIntersectionGroupProto(UniversalBaseModel):
    """
    Our TYPE_INTERSECTION features model the point where one or more segments terminate. This is topological definition: it may not match what a typical user would think of as an "intersection". Consider the intersections where Hayes, Market, Larkin, and 9th Street meet near (37.77765, -122.41638) in San Francisco. Most people would probably consider this a single feature, even though we model it as four separate TYPE_INTERSECTION features. The TYPE_INTERSECTION_GROUP is used to model the user's concept of a real-world intersection, which also includes turn lanes or a whole roundabout (a logical intersection). For the purposes of modeling turn restrictions and lane connections, a smaller grouping is needed to model the "core" part of the intersection where there are no lane markings. This is called a core or artifact group. An intersection group must contain at least two intersections or add some information (e.g. a name or a polygon) compared to the intersection itself, or else must not exist. The standard feature properties are interpreted as follows: name - Can be used to specify any "special" names associated with this intersection (e.g. Reads Corner intersection, PEI, Canada). Intersections that are named according to their cross streets do not need to specify this field, since this can be determined by looking at the routes associated with each segment. address - This should always be empty. point - Specifies the center of the intersection. This is basically the point where the intersection name should be rendered. Can be omitted in favor of a polygon. polyline - This should always be empty. polygon - Specifies the two-dimensional extent of the intersection. This may substitute to the point field, though having a center set is desirable in this case. child - This should always be empty.
    """

    child_group: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="childGroup"),
        pydantic.Field(
            alias="childGroup", description="All artifact intersection groups that are in this logical group."
        ),
    ] = None
    """
    All artifact intersection groups that are in this logical group.
    """

    group_type: typing_extensions.Annotated[
        typing.Optional[GeostoreIntersectionGroupProtoGroupType],
        FieldMetadata(alias="groupType"),
        pydantic.Field(alias="groupType"),
    ] = None
    intersection: typing.Optional[typing.List[GeostoreFeatureIdProto]] = pydantic.Field(default=None)
    """
    The list of TYPE_INTERSECTION features that form this intersection group, but are NOT in any of this group's child groups. This could be an empty list, though that is sub-optimal. Even an empty list would allow the paint team to draw a label for a named intersection, but a non-empty list would, for example, enable PathFinder to generate better directions. Each of the TYPE_INTERSECTION feature referred here must refer back to this feature in its IntersectionProto.
    """

    parent_group: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="parentGroup"),
        pydantic.Field(
            alias="parentGroup",
            description="Parent logical intersection group. An artifact group that does not have an associated parent logical group is assumed to be both an artifact and logical group.",
        ),
    ] = None
    """
    Parent logical intersection group. An artifact group that does not have an associated parent logical group is assumed to be both an artifact and logical group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
