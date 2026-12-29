

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity


class Sensitivity(UniversalBaseModel):
    continuum: typing.Optional[Quantity] = pydantic.Field(default=None)
    """
    Continuum observation
    """

    spectral: typing.Optional[Quantity] = pydantic.Field(default=None)
    """
    Spectral observation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
