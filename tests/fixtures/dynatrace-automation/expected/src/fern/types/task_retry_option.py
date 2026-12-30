

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .task_retry_option_count import TaskRetryOptionCount
from .task_retry_option_delay import TaskRetryOptionDelay


class TaskRetryOption(UniversalBaseModel):
    count: TaskRetryOptionCount = pydantic.Field()
    """
    Specifies a maximum number of times that a task can be repeated in case it fails on execution.
    """

    delay: typing.Optional[TaskRetryOptionDelay] = pydantic.Field(default=None)
    """
    Specifies a delay in seconds between subsequent task retries
    """

    failed_loop_iterations_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="failedLoopIterationsOnly"),
        pydantic.Field(
            alias="failedLoopIterationsOnly",
            description="Specifies whether retrying the failed iterations or the whole loop. Default: True.",
        ),
    ] = None
    """
    Specifies whether retrying the failed iterations or the whole loop. Default: True.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
