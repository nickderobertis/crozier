

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snippets_leadingtext_leading_text_annotation import SnippetsLeadingtextLeadingTextAnnotation
from .snippets_leadingtext_leading_text_info_type import SnippetsLeadingtextLeadingTextInfoType


class SnippetsLeadingtextLeadingTextInfo(UniversalBaseModel):
    begin_pos: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginPos"),
        pydantic.Field(
            alias="beginPos",
            description="Leading text start position, byte offset of page content. The offset is got in ParseMaster. So it is the offset after the content is converted to UTF8.",
        ),
    ] = None
    """
    Leading text start position, byte offset of page content. The offset is got in ParseMaster. So it is the offset after the content is converted to UTF8.
    """

    leadingtext: typing.Optional[typing.List[SnippetsLeadingtextLeadingTextAnnotation]] = pydantic.Field(default=None)
    """
    Note: You can also use it to save multiple leading text candidates.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    UTF8 text, for alignment when using reusableinfo. The text is not available in docjoins.
    """

    type: typing.Optional[SnippetsLeadingtextLeadingTextInfoType] = pydantic.Field(default=None)
    """
    Type of leading text which is optimized for this type of document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
