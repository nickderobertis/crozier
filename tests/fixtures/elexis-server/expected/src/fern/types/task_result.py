

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .local_date_time import LocalDateTime
from .task_state import TaskState


class TaskResult(UniversalBaseModel):
    id: typing.Optional[str] = None
    state: typing.Optional[TaskState] = None
    task_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskId"), pydantic.Field(alias="taskId")
    ] = None
    task_reference_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskReferenceId"), pydantic.Field(alias="taskReferenceId")
    ] = None
    create_time: typing_extensions.Annotated[
        typing.Optional[LocalDateTime], FieldMetadata(alias="createTime"), pydantic.Field(alias="createTime")
    ] = None
    finish_time: typing_extensions.Annotated[
        typing.Optional[LocalDateTime], FieldMetadata(alias="finishTime"), pydantic.Field(alias="finishTime")
    ] = None
    run_context: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]], FieldMetadata(alias="runContext"), pydantic.Field(alias="runContext")
    ] = None
    result: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
