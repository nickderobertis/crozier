

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_ingestion import HealthIngestion


class RestartOutcome(UniversalBaseModel):
    """
    Result of POST /v1/admin/restart-ingestion
    """

    restarted: bool = pydantic.Field()
    """
    True when the ingestion loop confirmed `loopRunning=true` within the 5s timeout. False means the loop is still coming up (e.g. chain unreachable); operator UI should poll /v1/health to track readiness.
    """

    status: HealthIngestion = pydantic.Field()
    """
    Post-restart snapshot of the ingestion-loop state
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
