

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .thread_object_tool_resources_code_interpreter import ThreadObjectToolResourcesCodeInterpreter
from .thread_object_tool_resources_file_search import ThreadObjectToolResourcesFileSearch


class ThreadObjectToolResources(UniversalBaseModel):
    """
    A set of resources that are made available to the assistant's tools in this thread. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    """

    code_interpreter: typing.Optional[ThreadObjectToolResourcesCodeInterpreter] = None
    file_search: typing.Optional[ThreadObjectToolResourcesFileSearch] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
