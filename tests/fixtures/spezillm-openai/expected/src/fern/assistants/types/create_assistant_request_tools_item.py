

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.assistant_tools_file_search_file_search import AssistantToolsFileSearchFileSearch
from ...types.function_object import FunctionObject


class CreateAssistantRequestToolsItem_CodeInterpreter(UniversalBaseModel):
    type: typing.Literal["code_interpreter"] = "code_interpreter"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateAssistantRequestToolsItem_FileSearch(UniversalBaseModel):
    type: typing.Literal["file_search"] = "file_search"
    file_search: typing.Optional[AssistantToolsFileSearchFileSearch] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateAssistantRequestToolsItem_Function(UniversalBaseModel):
    type: typing.Literal["function"] = "function"
    function: FunctionObject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CreateAssistantRequestToolsItem = typing_extensions.Annotated[
    typing.Union[
        CreateAssistantRequestToolsItem_CodeInterpreter,
        CreateAssistantRequestToolsItem_FileSearch,
        CreateAssistantRequestToolsItem_Function,
    ],
    pydantic.Field(discriminator="type"),
]
