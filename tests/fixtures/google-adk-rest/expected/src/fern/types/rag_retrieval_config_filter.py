

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RagRetrievalConfigFilter(UniversalBaseModel):
    """
    Config for filters. This data type is not supported in Gemini API.
    """

    metadata_filter: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="metadataFilter"),
        pydantic.Field(alias="metadataFilter", description="Optional. String for metadata filtering."),
    ] = None
    """
    Optional. String for metadata filtering.
    """

    vector_distance_threshold: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vectorDistanceThreshold"),
        pydantic.Field(
            alias="vectorDistanceThreshold",
            description="Optional. Only returns contexts with vector distance smaller than the threshold.",
        ),
    ] = None
    """
    Optional. Only returns contexts with vector distance smaller than the threshold.
    """

    vector_similarity_threshold: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vectorSimilarityThreshold"),
        pydantic.Field(
            alias="vectorSimilarityThreshold",
            description="Optional. Only returns contexts with vector similarity larger than the threshold.",
        ),
    ] = None
    """
    Optional. Only returns contexts with vector similarity larger than the threshold.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
