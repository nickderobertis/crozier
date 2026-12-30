

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .resource_status import ResourceStatus
from .server_status_mode import ServerStatusMode


class ServerStatus(UniversalBaseModel):
    active_sessions: typing.Optional[int] = None
    active_window_seconds: typing.Optional[int] = None
    api: ResourceStatus
    compute: typing.Optional[ResourceStatus] = None
    mode: ServerStatusMode
    parallel_capacity: typing.Optional[int] = None
    queued_jobs: typing.Optional[int] = None
    refresh_seconds: typing.Optional[int] = None
    running_jobs: typing.Optional[int] = None
    sampled_at: dt.datetime
    waiting_sessions: typing.Optional[int] = None
    workspace_capacity: typing.Optional[int] = None
    workspaces: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
