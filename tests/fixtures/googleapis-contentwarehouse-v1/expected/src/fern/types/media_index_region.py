

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_content_starburst_version_group import ImageContentStarburstVersionGroup
from .media_index_boundingbox import MediaIndexBoundingbox
from .media_index_entity_field import MediaIndexEntityField
from .media_index_sparse_float_vector import MediaIndexSparseFloatVector


class MediaIndexRegion(UniversalBaseModel):
    """
    Metadata associated with a region in an image. NEXT_ID: 14
    """

    bounding_box: typing_extensions.Annotated[
        typing.Optional[MediaIndexBoundingbox],
        FieldMetadata(alias="boundingBox"),
        pydantic.Field(alias="boundingBox", description="The bounding box corresponding to the region."),
    ] = None
    """
    The bounding box corresponding to the region.
    """

    entity_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[MediaIndexEntityField]],
        FieldMetadata(alias="entityFields"),
        pydantic.Field(alias="entityFields", description="Detected Entities found within this region."),
    ] = None
    """
    Detected Entities found within this region.
    """

    labels: typing.Optional[MediaIndexSparseFloatVector] = pydantic.Field(default=None)
    """
    The labels associated with the region encoded as a SparseFloatVector to facilitate dot product computation during sorting. The columns are the fingerprints of the labels and the values are the corresponding confidence scores. The vector is L2 normalized.
    """

    primi_apparel_features_v2: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primiApparelFeaturesV2"),
        pydantic.Field(alias="primiApparelFeaturesV2", description="PRIMI Apparel Features v2 embedding and tokens."),
    ] = None
    """
    PRIMI Apparel Features v2 embedding and tokens.
    """

    primi_apparel_tokens_v2: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="primiApparelTokensV2"),
        pydantic.Field(alias="primiApparelTokensV2"),
    ] = None
    primi_generic_features_v25: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primiGenericFeaturesV25"),
        pydantic.Field(
            alias="primiGenericFeaturesV25", description="PRIMI Generic Features v2.5 embedding and tokens."
        ),
    ] = None
    """
    PRIMI Generic Features v2.5 embedding and tokens.
    """

    primi_generic_tokens_v25: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="primiGenericTokensV25"),
        pydantic.Field(alias="primiGenericTokensV25"),
    ] = None
    starburst_features_v4: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="starburstFeaturesV4"),
        pydantic.Field(alias="starburstFeaturesV4", description="Starburst v4 embedding and tokens."),
    ] = None
    """
    Starburst v4 embedding and tokens.
    """

    starburst_features_v5: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="starburstFeaturesV5"),
        pydantic.Field(alias="starburstFeaturesV5", description="Starburst v5 embedding and tokens."),
    ] = None
    """
    Starburst v5 embedding and tokens.
    """

    starburst_tokens_v4: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="starburstTokensV4"),
        pydantic.Field(alias="starburstTokensV4"),
    ] = None
    starburst_tokens_v5: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="starburstTokensV5"),
        pydantic.Field(alias="starburstTokensV5"),
    ] = None
    starburst_v4: typing_extensions.Annotated[
        typing.Optional[ImageContentStarburstVersionGroup],
        FieldMetadata(alias="starburstV4"),
        pydantic.Field(alias="starburstV4"),
    ] = None
    starburst_v5: typing_extensions.Annotated[
        typing.Optional[ImageContentStarburstVersionGroup],
        FieldMetadata(alias="starburstV5"),
        pydantic.Field(alias="starburstV5"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
