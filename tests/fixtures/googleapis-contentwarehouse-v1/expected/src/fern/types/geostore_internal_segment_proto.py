

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_internal_segment_proto_lane_connection_reference import (
    GeostoreInternalSegmentProtoLaneConnectionReference,
)
from .geostore_restriction_proto import GeostoreRestrictionProto


class GeostoreInternalSegmentProto(UniversalBaseModel):
    """
    Internal-only proto used to express additional information about segments. This is intended for communicating extra information between editing clients and the repository, and should not be used by or visible to clients. WARNING - if you add new fields to InternalSegmentProto, make sure that geostore/tools/internal/mr-mergesegments_test.cc is aware of them.
    """

    disallowed_connections: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreInternalSegmentProtoLaneConnectionReference]],
        FieldMetadata(alias="disallowedConnections"),
        pydantic.Field(
            alias="disallowedConnections",
            description="A list of lane connections that are explicitly not allowed to be added. NOTE: This should never reference existing lane connections on this segment.",
        ),
    ] = None
    """
    A list of lane connections that are explicitly not allowed to be added. NOTE: This should never reference existing lane connections on this segment.
    """

    disallowed_primary_connection: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreInternalSegmentProtoLaneConnectionReference]],
        FieldMetadata(alias="disallowedPrimaryConnection"),
        pydantic.Field(
            alias="disallowedPrimaryConnection",
            description="A list of lane connections which cannot have the primary_connection bit set.",
        ),
    ] = None
    """
    A list of lane connections which cannot have the primary_connection bit set.
    """

    travel_allowance: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreRestrictionProto]],
        FieldMetadata(alias="travelAllowance"),
        pydantic.Field(
            alias="travelAllowance",
            description="The set of restrictions that apply to this segment; these are actually *POSITIVE* restrictions, i.e. they are known to be allowed.",
        ),
    ] = None
    """
    The set of restrictions that apply to this segment; these are actually *POSITIVE* restrictions, i.e. they are known to be allowed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
