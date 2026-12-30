

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudDocumentaiV1DocumentTextAnchorTextSegment(UniversalBaseModel):
    """
    A text segment in the Document.text. The indices may be out of bounds which indicate that the text extends into another document shard for large sharded documents. See ShardInfo.text_offset
    """

    end_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endIndex"),
        pydantic.Field(
            alias="endIndex", description="TextSegment half open end UTF-8 char index in the Document.text."
        ),
    ] = None
    """
    TextSegment half open end UTF-8 char index in the Document.text.
    """

    start_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startIndex"),
        pydantic.Field(alias="startIndex", description="TextSegment start UTF-8 char index in the Document.text."),
    ] = None
    """
    TextSegment start UTF-8 char index in the Document.text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
