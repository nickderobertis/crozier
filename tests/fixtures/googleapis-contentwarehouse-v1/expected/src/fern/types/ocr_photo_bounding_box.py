

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocr_photo_curved_bounding_box import OcrPhotoCurvedBoundingBox


class OcrPhotoBoundingBox(UniversalBaseModel):
    """
    Bounding box of patch containing line, word or symbol.
    """

    angle: typing.Optional[float] = pydantic.Field(default=None)
    """
    Angle of rotation of (in degrees, clockwise is positive) of the box about the top-left corner.
    """

    curved_box: typing_extensions.Annotated[
        typing.Optional[OcrPhotoCurvedBoundingBox],
        FieldMetadata(alias="curvedBox"),
        pydantic.Field(alias="curvedBox", description="Sequence of rotated boxes that tightly enclose the text."),
    ] = None
    """
    Sequence of rotated boxes that tightly enclose the text.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Box height (bottom pixels at top + height - 1).
    """

    left: typing.Optional[int] = pydantic.Field(default=None)
    """
    x coordinate of top-left corner
    """

    top: typing.Optional[int] = pydantic.Field(default=None)
    """
    y coordinate of top-left corner
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Box width (rightmost pixels at left + width - 1).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
