

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .video_assets_venom_transition_objective import VideoAssetsVenomTransitionObjective
from .video_assets_venom_transition_outcome import VideoAssetsVenomTransitionOutcome


class VideoAssetsVenomTransition(UniversalBaseModel):
    """
    As video mutations are reconciled by Venom, we can tell if the ingredient did or did not reach certain objectives. When processing has completed, all objectives will have a corresponding transition. All transitions are reset for every mutation, but will take into account assets outside of that mutation. For example, if Asset X fails, and was part of "OBJECTIVE_PRIMARY_ASSETS_DONE", a rerun of Asset Y is destined to result in OUTCOME_FAILED, regardless of the fate of Asset Y. Some phenonema have effects on most or all Objectives. For example, a bad input file will result on OUTCOME_INFEASIBLE across the board (eventually, for now it's just GO_LIVE and DO_ALL, work in progress), and a failure to produce Format 18 will cause OUTCOME_FAILED across most Objectives.
    """

    objective: typing.Optional[VideoAssetsVenomTransitionObjective] = pydantic.Field(default=None)
    """
    The objective this transition is about. REQUIRED.
    """

    outcome: typing.Optional[VideoAssetsVenomTransitionOutcome] = pydantic.Field(default=None)
    """
    Whether the objective is reached or not. REQUIRED.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional debug string indicating the reason for this transition. This is typically omitted for OUTCOME_SUCCESS. e.g. "The video's content is invalid due to failed blobstore cloning."
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
