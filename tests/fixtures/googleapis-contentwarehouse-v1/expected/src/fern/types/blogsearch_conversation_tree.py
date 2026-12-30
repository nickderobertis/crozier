

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .blogsearch_conversation_node import BlogsearchConversationNode


class BlogsearchConversationTree(UniversalBaseModel):
    conv_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="convId"),
        pydantic.Field(alias="convId", description="The id of this conversation."),
    ] = None
    """
    The id of this conversation.
    """

    nodes: typing.Optional[typing.List[BlogsearchConversationNode]] = pydantic.Field(default=None)
    """
    The nodes in this conversation. No particular order is assumed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
