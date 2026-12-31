

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_liveness_data_status import HealthLivenessDataStatus


class HealthLivenessData(UniversalBaseModel):
    """
    Liveness payload. `GET /api/v1/health` deliberately touches no external dependency, so uptime
    checks do not wake database compute — it reports only that the Node.js process is responding.
    """

    status: HealthLivenessDataStatus
    timestamp: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
