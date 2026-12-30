

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .task_active import TaskActive
from .task_concurrency import TaskConcurrency
from .task_condition_option import TaskConditionOption
from .task_position import TaskPosition
from .task_retry_option import TaskRetryOption
from .task_timeout import TaskTimeout


class Task(UniversalBaseModel):
    name: typing.Optional[str] = None
    action: typing.Optional[str] = None
    description: typing.Optional[str] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None
    active: typing.Optional[TaskActive] = pydantic.Field(default=None)
    """
    Specifies whether a task should be skipped as a no operation or not.
    """

    position: typing.Optional[TaskPosition] = None
    custom_sample_result: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="customSampleResult"),
        pydantic.Field(alias="customSampleResult"),
    ] = None
    predecessors: typing.Optional[typing.List[str]] = None
    conditions: typing.Optional[TaskConditionOption] = None
    with_items: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="withItems"), pydantic.Field(alias="withItems")
    ] = None
    concurrency: typing.Optional[TaskConcurrency] = None
    retry: typing.Optional[TaskRetryOption] = None
    timeout: typing.Optional[TaskTimeout] = pydantic.Field(default=None)
    """
    Specifies a default task timeout. 15 * 60 (15min) is used when not set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
