

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateMessageRequestAttachmentsItemToolsItem_CodeInterpreter(UniversalBaseModel):
    type: typing.Literal["code_interpreter"] = "code_interpreter"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateMessageRequestAttachmentsItemToolsItem_FileSearch(UniversalBaseModel):
    type: typing.Literal["file_search"] = "file_search"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CreateMessageRequestAttachmentsItemToolsItem = typing_extensions.Annotated[
    typing.Union[
        CreateMessageRequestAttachmentsItemToolsItem_CodeInterpreter,
        CreateMessageRequestAttachmentsItemToolsItem_FileSearch,
    ],
    pydantic.Field(discriminator="type"),
]
