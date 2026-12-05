

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_tools_file_search_file_search import AssistantToolsFileSearchFileSearch


class AssistantToolsFileSearch(UniversalBaseModel):
    file_search: typing.Optional[AssistantToolsFileSearchFileSearch] = pydantic.Field(default=None)
    """
    Overrides for the file search tool.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
