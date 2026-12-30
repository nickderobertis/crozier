

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deployment_response_model_source import DeploymentResponseModelSource
from .deployment_response_performance import DeploymentResponsePerformance
from .deployment_response_status import DeploymentResponseStatus


class DeploymentResponse(UniversalBaseModel):
    id: str
    name: str
    model_source: DeploymentResponseModelSource
    model_id: str
    region: str
    performance: DeploymentResponsePerformance
    min_replicas: int
    max_replicas: int
    notes: typing.Optional[str] = None
    status: DeploymentResponseStatus
    status_reason: typing.Optional[str] = None
    activated_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
