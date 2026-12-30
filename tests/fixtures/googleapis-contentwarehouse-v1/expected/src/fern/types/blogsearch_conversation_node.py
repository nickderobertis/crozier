

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlogsearchConversationNode(UniversalBaseModel):
    author_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorName"),
        pydantic.Field(
            alias="authorName", description="The username of the author of the microblog post represented by this node."
        ),
    ] = None
    """
    The username of the author of the microblog post represented by this node.
    """

    children: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of docids of child nodes.
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The creation date of the doc.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Docid of the microblog post represented by this node.
    """

    parent: typing.Optional[str] = pydantic.Field(default=None)
    """
    The docid of the parent node. The root of the tree will leave this empty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
