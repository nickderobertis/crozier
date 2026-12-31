

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TransposeMatrixReport(UniversalBaseModel):
    """
    Report indicating whether a matrix is detected as transposed
    """

    detected: bool = pydantic.Field()
    """
    True if the matrix is detected as transposed, false otherwise
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
