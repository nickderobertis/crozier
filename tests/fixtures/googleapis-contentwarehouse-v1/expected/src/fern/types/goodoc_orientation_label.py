

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_orientation_label_orientation import GoodocOrientationLabelOrientation
from .goodoc_orientation_label_textline_order import GoodocOrientationLabelTextlineOrder
from .goodoc_orientation_label_writing_direction import GoodocOrientationLabelWritingDirection


class GoodocOrientationLabel(UniversalBaseModel):
    """
    OrientationLabel groups the details about orientation and reading order.
    """

    deskew_angle: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deskewAngle"),
        pydantic.Field(
            alias="deskewAngle",
            description="After rotating so that the text orientation is upright, how many radians does one have to rotate the block anti-clockwise for it to be level? We guarantee: -Pi/4 <= deskew_angle <= Pi/4",
        ),
    ] = None
    """
    After rotating so that the text orientation is upright, how many radians does one have to rotate the block anti-clockwise for it to be level? We guarantee: -Pi/4 <= deskew_angle <= Pi/4
    """

    mirrored: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether a text line is mirrored (e.g. reflected in a shiny surface or seen through the opposite side of a storefront window). The intent is that this is a quality of the text line image. It needs to be reflected according to a vertical axis along the direction of upright characters to make it readable. This does not affect the shape of the bounding box. A mirrored line with top to bottom writing remains top to bottom. A mirrored horizontal line will flip left to right. However any child entities (symbols) will remain in the same order, and the writing direction imposed by the language (ltr or rtl) will remain the same.
    """

    orientation: typing.Optional[GoodocOrientationLabelOrientation] = None
    textline_order: typing_extensions.Annotated[
        typing.Optional[GoodocOrientationLabelTextlineOrder],
        FieldMetadata(alias="textlineOrder"),
        pydantic.Field(alias="textlineOrder"),
    ] = None
    writing_direction: typing_extensions.Annotated[
        typing.Optional[GoodocOrientationLabelWritingDirection],
        FieldMetadata(alias="writingDirection"),
        pydantic.Field(alias="writingDirection"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
