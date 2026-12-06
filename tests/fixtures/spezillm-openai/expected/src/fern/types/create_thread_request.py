

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_message_request import CreateMessageRequest
from .create_thread_request_tool_resources import CreateThreadRequestToolResources
from .metadata import Metadata


class CreateThreadRequest(UniversalBaseModel):
    """
    Options to create a new thread. If no thread is provided when running a
    request, an empty thread will be created.
    """

    messages: typing.Optional[typing.List[CreateMessageRequest]] = pydantic.Field(default=None)
    """
    A list of [messages](/docs/api-reference/messages) to start the thread with.
    """

    tool_resources: typing.Optional[CreateThreadRequestToolResources] = pydantic.Field(default=None)
    """
    A set of resources that are made available to the assistant's tools in this thread. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    """

    metadata: typing.Optional[Metadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
