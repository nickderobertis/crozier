

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_entity_name_ratings_entity_name_rating_label import (
    RepositoryWebrefEntityNameRatingsEntityNameRatingLabel,
)
from .repository_webref_entity_name_ratings_entity_name_rating_source import (
    RepositoryWebrefEntityNameRatingsEntityNameRatingSource,
)


class RepositoryWebrefEntityNameRatingsEntityNameRating(UniversalBaseModel):
    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comment left by the rater to justify the rating decision.
    """

    label: typing.Optional[RepositoryWebrefEntityNameRatingsEntityNameRatingLabel] = None
    source: typing.Optional[RepositoryWebrefEntityNameRatingsEntityNameRatingSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
