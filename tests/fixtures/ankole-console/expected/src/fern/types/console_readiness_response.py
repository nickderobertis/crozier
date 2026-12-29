

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .console_readiness_agent import ConsoleReadinessAgent
from .console_readiness_model_profiles import ConsoleReadinessModelProfiles
from .console_readiness_provider import ConsoleReadinessProvider
from .console_readiness_signal_route import ConsoleReadinessSignalRoute
from .console_readiness_worker import ConsoleReadinessWorker


class ConsoleReadinessResponse(UniversalBaseModel):
    agent: ConsoleReadinessAgent
    completed_core_steps: int
    model_profiles: ConsoleReadinessModelProfiles
    provider: ConsoleReadinessProvider
    ready: bool
    signal_route: ConsoleReadinessSignalRoute
    total_core_steps: int
    worker: ConsoleReadinessWorker

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
