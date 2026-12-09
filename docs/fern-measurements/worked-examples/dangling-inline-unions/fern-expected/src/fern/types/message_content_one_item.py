

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MessageContentOneItem_Text(UniversalBaseModel):
    value: typing.Any
    type: typing.Literal["text"] = "text"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


class MessageContentOneItem_Image(UniversalBaseModel):
    value: typing.Any
    type: typing.Literal["image"] = "image"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


MessageContentOneItem = typing_extensions.Annotated[
    typing.Union[MessageContentOneItem_Text, MessageContentOneItem_Image], pydantic.Field(discriminator="type")
]
