

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CoordinatesDto(UniversalBaseModel):
    """
    Coordinates model
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Decimal Degrees (DD)
    """

    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Decimal Degrees (DD)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
