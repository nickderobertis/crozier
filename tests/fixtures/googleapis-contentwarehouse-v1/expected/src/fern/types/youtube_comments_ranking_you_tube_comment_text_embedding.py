

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class YoutubeCommentsRankingYouTubeCommentTextEmbedding(UniversalBaseModel):
    """
    Comment text embedding.
    """

    text_embedding: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="textEmbedding"),
        pydantic.Field(alias="textEmbedding", description="Comment text embedding."),
    ] = None
    """
    Comment text embedding.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
