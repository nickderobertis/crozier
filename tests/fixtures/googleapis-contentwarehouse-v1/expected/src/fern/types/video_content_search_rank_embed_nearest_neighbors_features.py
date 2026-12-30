

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchRankEmbedNearestNeighborsFeatures(UniversalBaseModel):
    """
    Rankembed neighbor neighbor features for the candidate query.
    """

    anchor_re_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="anchorReSimilarity"),
        pydantic.Field(
            alias="anchorReSimilarity",
            description="Rankembed similarity between the rankembed neighbor and the video anchor.",
        ),
    ] = None
    """
    Rankembed similarity between the rankembed neighbor and the video anchor.
    """

    nav_query_re_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="navQueryReSimilarity"),
        pydantic.Field(
            alias="navQueryReSimilarity",
            description="Rankembed similarity between the rankembed neighbor and the top navboost query of the video.",
        ),
    ] = None
    """
    Rankembed similarity between the rankembed neighbor and the top navboost query of the video.
    """

    re_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="reSimilarity"),
        pydantic.Field(
            alias="reSimilarity",
            description="Rankembed similarity between the rankembed neighbor and the original query candidate.",
        ),
    ] = None
    """
    Rankembed similarity between the rankembed neighbor and the original query candidate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
