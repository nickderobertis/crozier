

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .task_config import TaskConfig
from .task_dag_callbacks_item import TaskDagCallbacksItem
from .task_status import TaskStatus


class Task(UniversalBaseModel):
    """
    A task to be executed.
    """

    id: bytes
    name: str
    queue: typing.Optional[str] = None
    version: typing.Optional[int] = None
    parameters: typing.Optional[typing.Dict[str, typing.Any]] = None
    results: typing.Optional[typing.Dict[str, typing.Any]] = None
    errors: typing.Optional[typing.List[str]] = None
    retry_attempt: typing.Optional[int] = None
    status: typing.Optional[TaskStatus] = None
    submitted_at: typing.Optional[dt.datetime] = None
    retried_at: typing.Optional[dt.datetime] = None
    started_at: typing.Optional[dt.datetime] = None
    heartbeat_at: typing.Optional[dt.datetime] = None
    completed_at: typing.Optional[dt.datetime] = None
    task_config: typing.Optional[TaskConfig] = None
    dag_callbacks: typing.Optional[typing.List[TaskDagCallbacksItem]] = None
    parent_ids: typing.Optional[typing.List[str]] = None
    cron_id: typing.Optional[bytes] = None
    dag_run_id: typing.Optional[bytes] = None
    dag_run_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Task)
