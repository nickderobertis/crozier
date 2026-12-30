

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_youtube_comments_classification_proto_smart_suggestion import (
    VideoYoutubeCommentsClassificationProtoSmartSuggestion,
)


class VideoYoutubeCommentsClassificationProtoYouTubeCommentSmartReply(UniversalBaseModel):
    """
    Smart reply suggestions for comment.
    """

    smart_suggestions: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoYoutubeCommentsClassificationProtoSmartSuggestion]],
        FieldMetadata(alias="smartSuggestions"),
        pydantic.Field(
            alias="smartSuggestions",
            description="The order of the reply snippets in the list determines how they should be displayed in the UI and the client is not supposed to re-order the list using the scores.",
        ),
    ] = None
    """
    The order of the reply snippets in the list determines how they should be displayed in the UI and the client is not supposed to re-order the list using the scores.
    """

    suggestion_list_identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="suggestionListIdentifier"),
        pydantic.Field(
            alias="suggestionListIdentifier",
            description="Identifier (language_code, channel_id, etc) for the suggestion list from which the top k suggestions are selected.",
        ),
    ] = None
    """
    Identifier (language_code, channel_id, etc) for the suggestion list from which the top k suggestions are selected.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
