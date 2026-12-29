

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_doc_level_relevance_ratings import RepositoryWebrefDocLevelRelevanceRatings


class RepositoryWebrefAnnotationRatings(UniversalBaseModel):
    """
    Human ratings of webref annotations (document-level ratings, mention-level ratings, etc.).
    """

    doc_level_relevance_ratings: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefDocLevelRelevanceRatings],
        FieldMetadata(alias="docLevelRelevanceRatings"),
        pydantic.Field(alias="docLevelRelevanceRatings"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
