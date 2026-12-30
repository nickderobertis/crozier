

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_quality_constraint_star_type import NlpSemanticParsingLocalQualityConstraintStarType
from .nlp_semantic_parsing_local_star_ratings import NlpSemanticParsingLocalStarRatings


class NlpSemanticParsingLocalQualityConstraint(UniversalBaseModel):
    """
    Quality constraints about the establishment. In the future we can add to this message Zagat ratings, user reviews, etc. Next ID: 6.
    """

    best: typing.Optional[bool] = None
    highly_rated: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="highlyRated"), pydantic.Field(alias="highlyRated")
    ] = None
    star_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalQualityConstraintStarType],
        FieldMetadata(alias="starType"),
        pydantic.Field(alias="starType"),
    ] = None
    stars: typing.Optional[NlpSemanticParsingLocalStarRatings] = None
    unspecified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The user mentioned something about quality, but didn't mention a specific constraint. This is used to indicate an intent to remove all quality constraints, in queries like [forget the rating].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
