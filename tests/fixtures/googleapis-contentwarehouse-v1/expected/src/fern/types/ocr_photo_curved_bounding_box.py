

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocr_photo_curve import OcrPhotoCurve


class OcrPhotoCurvedBoundingBox(UniversalBaseModel):
    mid_line_curve: typing_extensions.Annotated[
        typing.Optional[OcrPhotoCurve],
        FieldMetadata(alias="midLineCurve"),
        pydantic.Field(alias="midLineCurve", description="The curve of points along the middle of the text line."),
    ] = None
    """
    The curve of points along the middle of the text line.
    """

    thickness: typing.Optional[float] = pydantic.Field(default=None)
    """
    If top_to_bottom is true, this is the width of the curved box. Otherwise, it is the height of the curved box.
    """

    top_to_bottom: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="topToBottom"),
        pydantic.Field(
            alias="topToBottom",
            description="If true, the curve is interpreted as top to bottom of the line image. Otherwise, it is from left to right.",
        ),
    ] = None
    """
    If true, the curve is interpreted as top to bottom of the line image. Otherwise, it is from left to right.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
