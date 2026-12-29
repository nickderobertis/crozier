

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity
from .surface_brightness_sensitivity import SurfaceBrightnessSensitivity


class Integration(UniversalBaseModel):
    weighted_continuum_sensitivity: typing.Optional[Quantity] = pydantic.Field(default=None)
    """
    weighted continuum sensitivity
    """

    weighted_spectral_sensitivity: typing.Optional[Quantity] = pydantic.Field(default=None)
    """
    weighted spectral sensitivity
    """

    total_continuum_sensitivity: typing.Optional[Quantity] = pydantic.Field(default=None)
    """
    Total continuum sensitivity
    """

    total_spectral_sensitivity: typing.Optional[Quantity] = pydantic.Field(default=None)
    """
    Total spectral sensitivity
    """

    surface_brightness_sensitivity: SurfaceBrightnessSensitivity = pydantic.Field()
    """
    Surface brightness sensitivity
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
