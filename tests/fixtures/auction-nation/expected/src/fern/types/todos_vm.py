

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lookup_dto import LookupDto
from .todo_list_dto import TodoListDto


class TodosVm(UniversalBaseModel):
    priority_levels: typing_extensions.Annotated[
        typing.Optional[typing.List[LookupDto]],
        FieldMetadata(alias="priorityLevels"),
        pydantic.Field(alias="priorityLevels"),
    ] = None
    lists: typing.Optional[typing.List[TodoListDto]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
