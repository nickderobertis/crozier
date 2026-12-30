

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_id import TaskId


class TaskStatus(UniversalBaseModel):
    task_id: TaskId
    task_type: str
    display_name: str = pydantic.Field()
    """
    Safe basename of the task's primary submitted filename for running and terminal headers.
    """

    status: str
    terminal: bool = pydantic.Field()
    """
    True when no further status transition is coming and pollers should stop: finished, failed, cancelled, cleaned:*, deleted:*. False while a transition may still follow: pending, queued, running, deleting:*. Pollers read this flag instead of mirroring the status vocabulary.
    """

    md5sum: typing.Optional[TaskId] = None
    status_url: str
    results_url: str
    result_available: bool = pydantic.Field()
    """
    True only when the finalized manifest currently exists and may be requested through results_url.
    """

    task_status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Current execution state when status retains a legacy compatibility message
    """

    error: typing.Optional[str] = None
    message: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
