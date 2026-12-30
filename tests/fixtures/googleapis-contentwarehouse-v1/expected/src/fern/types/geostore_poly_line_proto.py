

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_point_proto import GeostorePointProto
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostorePolyLineProto(UniversalBaseModel):
    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this polyline. NOTE: there are multiple PolyLineProto fields in the Geo Schema. Metadata here is only expected to be present on FeatureProto.polyline[].
    """

    temporary_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="temporaryData"),
        pydantic.Field(
            alias="temporaryData",
            description="A place for clients to attach arbitrary data to a polyline. Never set in MapFacts.",
        ),
    ] = None
    """
    A place for clients to attach arbitrary data to a polyline. Never set in MapFacts.
    """

    vertex: typing.Optional[typing.List[GeostorePointProto]] = pydantic.Field(default=None)
    """
    A sequence of vertices connected by geodesics (the equivalent of straight lines on the sphere). Adjacent vertices are connected by the shorter of the two geodesics that connect them, i.e. all edges are 180 degrees or less. Note that the edge definition becomes numerically unstable as the arc length approaches 180 degrees. Polylines are generally expected to be non-self-intersecting, but any such restriction is imposed by the user of the polyline rather than the polyline itself.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
