

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .thread_object_object import ThreadObjectObject
from .thread_object_tool_resources import ThreadObjectToolResources


class ThreadObject(UniversalBaseModel):
    """
    Represents a thread that contains [messages](/docs/api-reference/messages).
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    object: ThreadObjectObject = pydantic.Field()
    """
    The object type, which is always `thread`.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the thread was created.
    """

    tool_resources: typing.Optional[ThreadObjectToolResources] = pydantic.Field(default=None)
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
