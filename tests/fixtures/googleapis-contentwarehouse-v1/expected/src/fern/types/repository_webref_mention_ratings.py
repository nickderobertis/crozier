

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_mention_ratings_mention_match_item import RepositoryWebrefMentionRatingsMentionMatchItem
from .repository_webref_mention_ratings_single_mention_rating import RepositoryWebrefMentionRatingsSingleMentionRating


class RepositoryWebrefMentionRatings(UniversalBaseModel):
    """
    Per document mention ratings. Next id: 10
    """

    begin: typing.Optional[int] = pydantic.Field(default=None)
    """
    Byte offsets of the mention.
    """

    end: typing.Optional[int] = None
    mention_match: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefMentionRatingsMentionMatchItem]],
        FieldMetadata(alias="mentionMatch"),
        pydantic.Field(alias="mentionMatch"),
    ] = None
    single_mention_rating: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefMentionRatingsSingleMentionRating]],
        FieldMetadata(alias="singleMentionRating"),
        pydantic.Field(alias="singleMentionRating"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
