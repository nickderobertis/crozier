

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .www_snippet_response import WwwSnippetResponse


class GenericSnippetResponse(UniversalBaseModel):
    """
    The generic version of a snippet response
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Per-doc debug information."),
    ] = None
    """
    Per-doc debug information.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Servlet-specific response info.
    """

    snippet: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Lines of the snippet HTML. Typically gws concatenates these and lets the browser wrap. The values include trailing spaces, so inserting additional spaces is not necessary. However, for very old browsers, gws may insert break tags after each snippet line. This field is confusing and poorly named; "snippet_line" would be better. In particular, note that this does not return multiple snippets for a result. Nor are these fields the individual tidbits of the snippet.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title HTML. It may contain tags to denote query term matches. It may be already truncated and "..." is put instead (note that truncation does not always happen at the very end of the title text). However the existence of "..." does not guarantee that the snippet generation algorithm truncated it; e.g. webmasters themselves can write "...".
    """

    www_snippet_response: typing_extensions.Annotated[
        typing.Optional[WwwSnippetResponse],
        FieldMetadata(alias="wwwSnippetResponse"),
        pydantic.Field(
            alias="wwwSnippetResponse",
            description="Snippet-specific members (tag ids 16+, must be optional!) Example: optional NewContentResponse new_response;",
        ),
    ] = None
    """
    Snippet-specific members (tag ids 16+, must be optional!) Example: optional NewContentResponse new_response;
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
