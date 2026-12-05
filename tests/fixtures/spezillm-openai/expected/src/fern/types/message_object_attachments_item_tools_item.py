

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MessageObjectAttachmentsItemToolsItem_CodeInterpreter(UniversalBaseModel):
    type: typing.Literal["code_interpreter"] = "code_interpreter"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MessageObjectAttachmentsItemToolsItem_FileSearch(UniversalBaseModel):
    type: typing.Literal["file_search"] = "file_search"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


MessageObjectAttachmentsItemToolsItem = typing_extensions.Annotated[
    typing.Union[
        MessageObjectAttachmentsItemToolsItem_CodeInterpreter, MessageObjectAttachmentsItemToolsItem_FileSearch
    ],
    pydantic.Field(discriminator="type"),
]
