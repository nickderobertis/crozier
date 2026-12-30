

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .repository_webref_webref_attachment_metadata_feature_type import (
    RepositoryWebrefWebrefAttachmentMetadataFeatureType,
)


class RepositoryWebrefWebrefAttachmentMetadata(UniversalBaseModel):
    """
    Annotation metadata for an individual entity.
    """

    feature_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefWebrefAttachmentMetadataFeatureType],
        FieldMetadata(alias="featureType"),
        pydantic.Field(alias="featureType", description="Oyster Feature Type."),
    ] = None
    """
    Oyster Feature Type.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    Indicates which entity this message belongs to: encoded_mid[index].
    """

    lat_e7: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="latE7"),
        pydantic.Field(
            alias="latE7", description="Latitude and longitude of the location. Same format as geostore.PointProto."
        ),
    ] = None
    """
    Latitude and longitude of the location. Same format as geostore.PointProto.
    """

    lng_e7: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lngE7"), pydantic.Field(alias="lngE7")
    ] = None
    oyster_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="oysterId"),
        pydantic.Field(alias="oysterId", description="Oyster Feature ID of the location."),
    ] = None
    """
    Oyster Feature ID of the location.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
