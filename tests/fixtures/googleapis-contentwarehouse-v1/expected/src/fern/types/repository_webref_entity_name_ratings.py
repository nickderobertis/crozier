

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_entity_name_ratings_entity_name_rating import RepositoryWebrefEntityNameRatingsEntityNameRating


class RepositoryWebrefEntityNameRatings(UniversalBaseModel):
    """
    Stores all human ratings collected for a given entity name.
    """

    language: typing.Optional[str] = None
    name: typing.Optional[str] = None
    ratings: typing.Optional[typing.List[RepositoryWebrefEntityNameRatingsEntityNameRating]] = pydantic.Field(
        default=None
    )
    """
    Every entity name receives one or a few ratings from human raters.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Multiple tags can be assigned to a rated entity name. The tags can be used when computing metrics in the Name Eval, so that different metrics are computed separately for different sets of examples that have the same tag.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
