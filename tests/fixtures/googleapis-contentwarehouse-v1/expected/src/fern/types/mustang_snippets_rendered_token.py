

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mustang_snippets_rendered_token_section import MustangSnippetsRenderedTokenSection


class MustangSnippetsRenderedToken(UniversalBaseModel):
    """
    Tidbit token rendered in generating snippet/title.
    """

    bolded: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is the rendered token bolded (insided )
    """

    byte_offset_begin: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteOffsetBegin"),
        pydantic.Field(
            alias="byteOffsetBegin",
            description="Byte offset range in the rendered text that corresponds to this token. [byte_offset_begin, byte_offset_end) inclusive",
        ),
    ] = None
    """
    Byte offset range in the rendered text that corresponds to this token. [byte_offset_begin, byte_offset_end) inclusive
    """

    byte_offset_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteOffsetEnd"),
        pydantic.Field(alias="byteOffsetEnd", description="exclusive"),
    ] = None
    """
    exclusive
    """

    section: typing.Optional[MustangSnippetsRenderedTokenSection] = pydantic.Field(default=None)
    """
    Section and TokenPos of the token.
    """

    token_pos: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tokenPos"), pydantic.Field(alias="tokenPos")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
