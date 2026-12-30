

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .logprobs_result_candidate import LogprobsResultCandidate


class LogprobsResultTopCandidates(UniversalBaseModel):
    """
    A list of the top candidate tokens and their log probabilities at each decoding step.

    This can be used to see what other tokens the model considered.
    """

    candidates: typing.Optional[typing.List[LogprobsResultCandidate]] = pydantic.Field(default=None)
    """
    The list of candidate tokens, sorted by log probability in descending order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
