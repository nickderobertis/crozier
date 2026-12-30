

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeostoreCityJsonProtoTransformTranslate(UniversalBaseModel):
    """
    How the object will be moved along the x, y, and z axes, respectively.
    """

    x: typing.Optional[float] = None
    y: typing.Optional[float] = None
    z: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
