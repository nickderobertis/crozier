

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .todo_item_dto import TodoItemDto


class TodoListDto(UniversalBaseModel):
    id: typing.Optional[int] = None
    title: typing.Optional[str] = None
    colour: typing.Optional[str] = None
    items: typing.Optional[typing.List[TodoItemDto]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
