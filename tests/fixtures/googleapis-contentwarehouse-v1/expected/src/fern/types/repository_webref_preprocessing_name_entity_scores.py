

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefPreprocessingNameEntityScores(UniversalBaseModel):
    """
    Abstract, source independent scores. Next available tag: 7
    """

    prior_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="priorScore"),
        pydantic.Field(
            alias="priorScore",
            description="An unnormalized measure of how much evidence we have that this name variant refers to the key entity. Should be comparable to all scores from the same source for: - other entities having the same name variant - the open world score computed for this name variant",
        ),
    ] = None
    """
    An unnormalized measure of how much evidence we have that this name variant refers to the key entity. Should be comparable to all scores from the same source for: - other entities having the same name variant - the open world score computed for this name variant
    """

    volume_based_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="volumeBasedScore"),
        pydantic.Field(
            alias="volumeBasedScore",
            description="Prior score come from source that is quantifiable. artificial_score = prior_score - volume_based_score.",
        ),
    ] = None
    """
    Prior score come from source that is quantifiable. artificial_score = prior_score - volume_based_score.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
