

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class JudgeGroundTruthMetadata(UniversalBaseModel):
    """
    LLM-judge ground truth for a single judged action tool call.

    Scenarios whose executor submits a free-text action scored by an LLM
    judge surface the same three facts per call, attached by tool ``call_id``.
    """

    expected_actions: str
    judge_match: bool
    judge_explanation: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
