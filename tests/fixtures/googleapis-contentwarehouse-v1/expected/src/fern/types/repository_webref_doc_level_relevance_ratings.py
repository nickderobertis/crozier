

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_per_doc_relevance_ratings import RepositoryWebrefPerDocRelevanceRatings


class RepositoryWebrefDocLevelRelevanceRatings(UniversalBaseModel):
    """
    List of PerDocRelevanceRatings for Precision@5 evals done via ewok (template 2282).
    """

    per_doc_relevance_ratings: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefPerDocRelevanceRatings]],
        FieldMetadata(alias="perDocRelevanceRatings"),
        pydantic.Field(alias="perDocRelevanceRatings"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
