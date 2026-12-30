

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MustangReposWwwSnippetsCandidateFeature(UniversalBaseModel):
    """
    CandidateFeature contains a pair of feature name and score for a snippet candidate.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name corresponds to the names in WebChooserScorer::FeatureNames.
    """

    score: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
