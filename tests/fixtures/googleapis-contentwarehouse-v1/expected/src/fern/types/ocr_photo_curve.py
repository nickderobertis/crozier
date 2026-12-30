

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ocr_photo_curve_point import OcrPhotoCurvePoint


class OcrPhotoCurve(UniversalBaseModel):
    """
    Copy of ocr/goodoc/layout-common.proto:CurvedBoundingBox, temporary duplicated here to allow for on-device builds.
    """

    points: typing.Optional[typing.List[OcrPhotoCurvePoint]] = pydantic.Field(default=None)
    """
    The sequence of points that approximate the curve.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
