

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_error import RunError
from .run_status import RunStatus
from .task_type import TaskType
from .worker_info import WorkerInfo


class RunView(UniversalBaseModel):
    config_sha256: typing.Optional[str] = None
    created_at: dt.datetime
    dataset_id: typing.Optional[str] = None
    device: typing.Optional[str] = None
    error: typing.Optional[RunError] = None
    exit_code: typing.Optional[int] = None
    experiment_id: typing.Optional[str] = None
    finished_at: typing.Optional[dt.datetime] = None
    heartbeat_stale: typing.Optional[bool] = None
    idempotency_key: typing.Optional[str] = None
    last_event_seq: typing.Optional[int] = None
    last_heartbeat_at: typing.Optional[dt.datetime] = None
    model_key: typing.Optional[str] = None
    name: typing.Optional[str] = None
    parent_run_id: typing.Optional[str] = None
    progress_epoch: typing.Optional[int] = None
    progress_total_epochs: typing.Optional[int] = None
    result_id: typing.Optional[str] = None
    run_id: str
    schema_version: typing.Optional[int] = None
    started_at: typing.Optional[dt.datetime] = None
    status: RunStatus
    status_reason: typing.Optional[str] = None
    task: TaskType
    worker: typing.Optional[WorkerInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
