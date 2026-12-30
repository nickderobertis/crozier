

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PhotosVisionObjectrecMatrix2D(UniversalBaseModel):
    """
    A 2x2 float matrix.
    """

    xx: typing.Optional[float] = None
    xy: typing.Optional[float] = None
    yx: typing.Optional[float] = None
    yy: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
