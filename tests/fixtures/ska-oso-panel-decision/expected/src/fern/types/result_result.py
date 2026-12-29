

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantity import Quantity
from .surface_brightness_sensitivity import SurfaceBrightnessSensitivity


class ResultResult_IntegrationTime(UniversalBaseModel):
    """
    results specific to the observation/target combination
    """

    supplied_type: typing.Literal["integration_time"] = "integration_time"
    weighted_continuum_sensitivity: typing.Optional[Quantity] = None
    weighted_spectral_sensitivity: typing.Optional[Quantity] = None
    total_continuum_sensitivity: typing.Optional[Quantity] = None
    total_spectral_sensitivity: typing.Optional[Quantity] = None
    surface_brightness_sensitivity: SurfaceBrightnessSensitivity

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResultResult_Sensitivity(UniversalBaseModel):
    """
    results specific to the observation/target combination
    """

    supplied_type: typing.Literal["sensitivity"] = "sensitivity"
    continuum: typing.Optional[Quantity] = None
    spectral: typing.Optional[Quantity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ResultResult = typing_extensions.Annotated[
    typing.Union[ResultResult_IntegrationTime, ResultResult_Sensitivity], pydantic.Field(discriminator="supplied_type")
]
