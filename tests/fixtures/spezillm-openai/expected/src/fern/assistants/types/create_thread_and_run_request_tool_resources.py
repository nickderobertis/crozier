

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_thread_and_run_request_tool_resources_code_interpreter import (
    CreateThreadAndRunRequestToolResourcesCodeInterpreter,
)
from .create_thread_and_run_request_tool_resources_file_search import CreateThreadAndRunRequestToolResourcesFileSearch


class CreateThreadAndRunRequestToolResources(UniversalBaseModel):
    """
    A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    """

    code_interpreter: typing.Optional[CreateThreadAndRunRequestToolResourcesCodeInterpreter] = None
    file_search: typing.Optional[CreateThreadAndRunRequestToolResourcesFileSearch] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
