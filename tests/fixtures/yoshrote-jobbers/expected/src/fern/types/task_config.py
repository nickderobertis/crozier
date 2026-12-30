

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backoff_strategy import BackoffStrategy
from .dead_letter_policy import DeadLetterPolicy
from .task_shutdown_policy import TaskShutdownPolicy
from .task_status import TaskStatus


class TaskConfig(UniversalBaseModel):
    """
    Configuration for a task.
    """

    name: str
    version: typing.Optional[int] = None
    max_concurrent: typing.Optional[int] = None
    timeout: typing.Optional[int] = None
    max_retries: typing.Optional[int] = None
    retry_delay: typing.Optional[int] = None
    backoff_strategy: typing.Optional[BackoffStrategy] = None
    max_retry_delay: typing.Optional[int] = None
    on_shutdown: typing.Optional[TaskShutdownPolicy] = None
    dead_letter_policy: typing.Optional[DeadLetterPolicy] = None
    cleanup_on: typing.Optional[typing.List[TaskStatus]] = None
    max_heartbeat_interval: typing.Optional[str] = None
    function: typing.Optional[str] = None
    expected_exceptions: typing.Optional[typing.List[typing.Any]] = None
    dependency_graph: typing.Optional[typing.List[typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
