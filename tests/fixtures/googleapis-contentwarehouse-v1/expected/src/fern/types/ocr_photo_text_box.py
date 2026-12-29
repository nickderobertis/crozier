

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocr_photo_bounding_box import OcrPhotoBoundingBox
from .ocr_photo_text_box_content_type import OcrPhotoTextBoxContentType


class OcrPhotoTextBox(UniversalBaseModel):
    """
    Text with bounding box.
    """

    block_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="blockId"),
        pydantic.Field(alias="blockId", description="ID of the text block that this line belongs to."),
    ] = None
    """
    ID of the text block that this line belongs to.
    """

    box: typing.Optional[OcrPhotoBoundingBox] = pydantic.Field(default=None)
    """
    Text bounding box.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[OcrPhotoTextBoxContentType],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="Content type for this box."),
    ] = None
    """
    Content type for this box.
    """

    symbol_widths: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="symbolWidths"),
        pydantic.Field(alias="symbolWidths", description="Optional width of characters in the text."),
    ] = None
    """
    Optional width of characters in the text.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
