

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_token_alignment import VideoContentSearchTokenAlignment


class VideoContentSearchTextSimilarityFeatures(UniversalBaseModel):
    hypothesis_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hypothesisText"),
        pydantic.Field(
            alias="hypothesisText", description="The hypothesis text that was used for the token overlap calculation."
        ),
    ] = None
    """
    The hypothesis text that was used for the token overlap calculation.
    """

    hypothesis_text_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hypothesisTextTime"),
        pydantic.Field(alias="hypothesisTextTime", description="The time in ms for the hypothesis_text."),
    ] = None
    """
    The time in ms for the hypothesis_text.
    """

    reference_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="referenceText"), pydantic.Field(alias="referenceText")
    ] = None
    scoring_method_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scoringMethodName"),
        pydantic.Field(alias="scoringMethodName", description="Similarity scorer name."),
    ] = None
    """
    Similarity scorer name.
    """

    similarity_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="similarityScore"),
        pydantic.Field(
            alias="similarityScore",
            description="The similarity score given by the scoring method specified by the message scoring_method_name.",
        ),
    ] = None
    """
    The similarity score given by the scoring method specified by the message scoring_method_name.
    """

    token_match_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenMatchCount"),
        pydantic.Field(
            alias="tokenMatchCount", description="Token by token matching stats. Exact matched token count."
        ),
    ] = None
    """
    Token by token matching stats. Exact matched token count.
    """

    token_match_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="tokenMatchPercent"),
        pydantic.Field(
            alias="tokenMatchPercent",
            description="The token_overlap_count divided by the number of tokens in the hypothesis text.",
        ),
    ] = None
    """
    The token_overlap_count divided by the number of tokens in the hypothesis text.
    """

    word_alignment: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchTokenAlignment]],
        FieldMetadata(alias="wordAlignment"),
        pydantic.Field(alias="wordAlignment", description="Word by word alignment."),
    ] = None
    """
    Word by word alignment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
