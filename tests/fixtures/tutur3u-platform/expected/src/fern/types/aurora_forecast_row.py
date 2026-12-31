

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuroraForecastRow(UniversalBaseModel):
    id: typing.Optional[str] = None
    ws_id: typing.Optional[str] = None
    date: typing.Optional[str] = None
    auto_arima: typing.Optional[float] = None
    elasticnet: typing.Optional[float] = None
    lightgbm: typing.Optional[float] = None
    xgboost: typing.Optional[float] = None
    catboost: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
