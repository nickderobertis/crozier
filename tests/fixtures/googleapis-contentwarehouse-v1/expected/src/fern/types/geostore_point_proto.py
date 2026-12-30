

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostorePointProto(UniversalBaseModel):
    lat_e7: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="latE7"), pydantic.Field(alias="latE7")
    ] = None
    lng_e7: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lngE7"), pydantic.Field(alias="lngE7")
    ] = None
    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    NOTE: If removing metadata, remove 'option objc_class_prefix = "GS";' together. See cl/189921100. Field-level metadata for this point. NOTE: there are multiple PointProto fields in the Geo Schema. Metadata here is only expected to be present on FeatureProto.point[] and FeatureProto.center.
    """

    temporary_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="temporaryData"),
        pydantic.Field(
            alias="temporaryData",
            description="A place for clients to attach arbitrary data to a point. Never set in MapFacts.",
        ),
    ] = None
    """
    A place for clients to attach arbitrary data to a point. Never set in MapFacts.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
