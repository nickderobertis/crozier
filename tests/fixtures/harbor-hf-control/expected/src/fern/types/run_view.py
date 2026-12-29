

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_timing import AgentTiming
from .run_presentation import RunPresentation
from .run_pricing_corrections import RunPricingCorrections
from .run_record import RunRecord
from .run_state import RunState
from .run_view_status import RunViewStatus
from .shared_estimate import SharedEstimate


class RunView(UniversalBaseModel):
    record: RunRecord
    state: RunState
    status: RunViewStatus
    result: typing.Optional[typing.Dict[str, typing.Any]] = None
    pricing_corrections_available: typing.Optional[bool] = None
    pricing_corrections: typing.Optional[RunPricingCorrections] = None
    presentation_available: typing.Optional[bool] = pydantic.Field(default=None)
    """
    False when archive metadata cannot be validated or synchronized. Presentation is last-known only; null then means unknown, not unarchived. Ephemeral projection status, not durable metadata.
    """

    presentation: typing.Optional[RunPresentation] = None
    agent_timing: typing.Optional[AgentTiming] = None
    shared_estimate: typing.Optional[SharedEstimate] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
