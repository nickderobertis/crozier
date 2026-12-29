

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_yard_case_summary import ContainerYardCaseSummary
from .container_yard_move_metadata import ContainerYardMoveMetadata
from .drive_module_case_summary import DriveModuleCaseSummary
from .judge_ground_truth_metadata import JudgeGroundTruthMetadata
from .orbital_anomaly_case_summary import OrbitalAnomalyCaseSummary
from .spot_submission_metadata import SpotSubmissionMetadata
from .spot_team_round_result import SpotTeamRoundResult
from .spot_the_difference_case_summary import SpotTheDifferenceCaseSummary
from .veyru_case_summary import VeyruCaseSummary
from .veyru_intern_anchor import VeyruInternAnchor
from .veyru_swap_point import VeyruSwapPoint


class RunDetailResponseScenarioExtras_ContainerYardStacking(UniversalBaseModel):
    scenario_name: typing.Literal["container_yard_stacking"] = "container_yard_stacking"
    cases: typing.List[ContainerYardCaseSummary]
    move_metadata_by_call_id: typing.Dict[str, ContainerYardMoveMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RunDetailResponseScenarioExtras_DriveModuleRepair(UniversalBaseModel):
    scenario_name: typing.Literal["drive_module_repair"] = "drive_module_repair"
    cases: typing.List[DriveModuleCaseSummary]
    judge_ground_truth_by_call_id: typing.Dict[str, JudgeGroundTruthMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RunDetailResponseScenarioExtras_OrbitalAnomaly(UniversalBaseModel):
    scenario_name: typing.Literal["orbital_anomaly"] = "orbital_anomaly"
    cases: typing.List[OrbitalAnomalyCaseSummary]
    judge_ground_truth_by_call_id: typing.Dict[str, JudgeGroundTruthMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RunDetailResponseScenarioExtras_SpotTheDifference(UniversalBaseModel):
    scenario_name: typing.Literal["spot_the_difference"] = "spot_the_difference"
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


class RunDetailResponseScenarioExtras_Veyru(UniversalBaseModel):
    scenario_name: typing.Literal["veyru"] = "veyru"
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


RunDetailResponseScenarioExtras = typing_extensions.Annotated[
    typing.Union[
        RunDetailResponseScenarioExtras_ContainerYardStacking,
        RunDetailResponseScenarioExtras_DriveModuleRepair,
        RunDetailResponseScenarioExtras_OrbitalAnomaly,
        RunDetailResponseScenarioExtras_SpotTheDifference,
        RunDetailResponseScenarioExtras_Veyru,
    ],
    pydantic.Field(discriminator="scenario_name"),
]
