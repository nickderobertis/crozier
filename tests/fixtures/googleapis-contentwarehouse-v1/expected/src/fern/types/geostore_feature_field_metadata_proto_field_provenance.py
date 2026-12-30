

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_provenance_proto import GeostoreProvenanceProto
from .geostore_stable_field_path_proto import GeostoreStableFieldPathProto


class GeostoreFeatureFieldMetadataProtoFieldProvenance(UniversalBaseModel):
    field_path: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreStableFieldPathProto]],
        FieldMetadata(alias="fieldPath"),
        pydantic.Field(
            alias="fieldPath",
            description="Represents all fields for which this SourceInfo is valid. NOTE: Field paths are rooted at FeatureProto level.",
        ),
    ] = None
    """
    Represents all fields for which this SourceInfo is valid. NOTE: Field paths are rooted at FeatureProto level.
    """

    provenance: typing.Optional[GeostoreProvenanceProto] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
