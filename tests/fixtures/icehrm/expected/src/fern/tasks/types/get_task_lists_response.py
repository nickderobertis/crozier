

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.task_list import TaskList


class GetTaskListsResponse(UniversalBaseModel):
    total: typing.Optional[int] = None
    page: typing.Optional[int] = None
    limit: typing.Optional[int] = None
    task_lists: typing_extensions.Annotated[
        typing.Optional[typing.List[TaskList]], FieldMetadata(alias="taskLists"), pydantic.Field(alias="taskLists")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
