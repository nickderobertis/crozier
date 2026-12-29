

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .judge_ground_truth_metadata import JudgeGroundTruthMetadata
from .spot_submission_metadata import SpotSubmissionMetadata
from .spot_team_round_result import SpotTeamRoundResult
from .spot_the_difference_case_summary import SpotTheDifferenceCaseSummary


class SpotTheDifferenceRunExtras(UniversalBaseModel):
    """
    Scenario-specific run-detail payload surfaced for spot_the_difference runs.
    """

    cases: typing.List[SpotTheDifferenceCaseSummary]
    submission_metadata_by_call_id: typing.Dict[str, SpotSubmissionMetadata]
    team_results: typing.List[SpotTeamRoundResult]
    judge_ground_truth_by_call_id: typing.Dict[str, JudgeGroundTruthMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
