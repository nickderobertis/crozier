

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .judge_ground_truth_metadata import JudgeGroundTruthMetadata
from .veyru_case_summary import VeyruCaseSummary
from .veyru_intern_anchor import VeyruInternAnchor
from .veyru_swap_point import VeyruSwapPoint


class VeyruRunExtras(UniversalBaseModel):
    """
    Scenario-specific run-detail payload surfaced for Veyru runs.
    """

    cases: typing.List[VeyruCaseSummary]
    swap_point: typing.Optional[VeyruSwapPoint] = None
    intern_join: typing.Optional[VeyruInternAnchor] = None
    intern_takeover: typing.Optional[VeyruInternAnchor] = None
    judge_ground_truth_by_call_id: typing.Dict[str, JudgeGroundTruthMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
