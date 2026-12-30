

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_description_span_info import VideoContentSearchDescriptionSpanInfo
from .video_content_search_match_scores import VideoContentSearchMatchScores
from .video_content_search_text_match_info import VideoContentSearchTextMatchInfo


class VideoContentSearchListAnchorFeatures(UniversalBaseModel):
    """
    Anchor-level Metadata about list description anchors.
    """

    babel_match: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchTextMatchInfo],
        FieldMetadata(alias="babelMatch"),
        pydantic.Field(
            alias="babelMatch", description="The babel match info of the list anchor with its matched ASR text."
        ),
    ] = None
    """
    The babel match info of the list anchor with its matched ASR text.
    """

    description_span_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchDescriptionSpanInfo],
        FieldMetadata(alias="descriptionSpanInfo"),
        pydantic.Field(
            alias="descriptionSpanInfo",
            description="The description span metadata about list anchor when the anchor source is DESCRIPTION_SPANS.",
        ),
    ] = None
    """
    The description span metadata about list anchor when the anchor source is DESCRIPTION_SPANS.
    """

    list_item_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="listItemIndex"),
        pydantic.Field(
            alias="listItemIndex", description="The list item index of this anchor in the video description."
        ),
    ] = None
    """
    The list item index of this anchor in the video description.
    """

    match_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchMatchScores]],
        FieldMetadata(alias="matchScores"),
        pydantic.Field(
            alias="matchScores",
            description="The metadata about this list item's matches with different ASR snippets. This is currently used in the base model (DTW) to generate candidate anchors.",
        ),
    ] = None
    """
    The metadata about this list item's matches with different ASR snippets. This is currently used in the base model (DTW) to generate candidate anchors.
    """

    pretrigger_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pretriggerScore"),
        pydantic.Field(alias="pretriggerScore", description="The score from the pretrigger model."),
    ] = None
    """
    The score from the pretrigger model.
    """

    title_anchor_babel_match_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="titleAnchorBabelMatchScore"),
        pydantic.Field(
            alias="titleAnchorBabelMatchScore", description="Babel similarity between the anchor and the video title."
        ),
    ] = None
    """
    Babel similarity between the anchor and the video title.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
