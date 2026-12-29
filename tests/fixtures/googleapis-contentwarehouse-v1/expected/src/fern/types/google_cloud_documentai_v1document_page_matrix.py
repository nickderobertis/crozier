

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDocumentaiV1DocumentPageMatrix(UniversalBaseModel):
    """
    Representation for transformation matrix, intended to be compatible and used with OpenCV format for image manipulation.
    """

    cols: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of columns in the matrix.
    """

    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    The matrix data.
    """

    rows: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of rows in the matrix.
    """

    type: typing.Optional[int] = pydantic.Field(default=None)
    """
    This encodes information about what data type the matrix uses. For example, 0 (CV_8U) is an unsigned 8-bit image. For the full list of OpenCV primitive data types, please refer to https://docs.opencv.org/4.3.0/d1/d1b/group__core__hal__interface.html
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
