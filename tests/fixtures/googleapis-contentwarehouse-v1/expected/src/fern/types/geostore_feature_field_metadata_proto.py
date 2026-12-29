

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_field_metadata_proto_field_provenance import GeostoreFeatureFieldMetadataProtoFieldProvenance


class GeostoreFeatureFieldMetadataProto(UniversalBaseModel):
    """
    Provenance information for sub-fields of this feature - go/subfield-provenance.
    """

    field_provenance: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureFieldMetadataProtoFieldProvenance]],
        FieldMetadata(alias="fieldProvenance"),
        pydantic.Field(alias="fieldProvenance"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
