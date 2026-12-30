

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TodoItemDto(UniversalBaseModel):
    id: typing.Optional[int] = None
    list_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="listId"), pydantic.Field(alias="listId")
    ] = None
    title: typing.Optional[str] = None
    done: typing.Optional[bool] = None
    priority: typing.Optional[int] = None
    note: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
