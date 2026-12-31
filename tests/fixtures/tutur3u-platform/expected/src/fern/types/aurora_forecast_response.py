

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aurora_forecast_row import AuroraForecastRow


class AuroraForecastResponse(UniversalBaseModel):
    statistical_forecast: typing.List[AuroraForecastRow]
    ml_forecast: typing.List[AuroraForecastRow]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
