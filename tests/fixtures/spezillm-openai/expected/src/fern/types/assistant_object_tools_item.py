

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_tools_file_search_file_search import AssistantToolsFileSearchFileSearch
from .function_object import FunctionObject


class AssistantObjectToolsItem_CodeInterpreter(UniversalBaseModel):
    type: typing.Literal["code_interpreter"] = "code_interpreter"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AssistantObjectToolsItem_FileSearch(UniversalBaseModel):
    type: typing.Literal["file_search"] = "file_search"
    file_search: typing.Optional[AssistantToolsFileSearchFileSearch] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AssistantObjectToolsItem_Function(UniversalBaseModel):
    type: typing.Literal["function"] = "function"
    function: FunctionObject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AssistantObjectToolsItem = typing_extensions.Annotated[
    typing.Union[
        AssistantObjectToolsItem_CodeInterpreter, AssistantObjectToolsItem_FileSearch, AssistantObjectToolsItem_Function
    ],
    pydantic.Field(discriminator="type"),
]
