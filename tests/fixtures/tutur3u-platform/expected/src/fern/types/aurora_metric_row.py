

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuroraMetricRow(UniversalBaseModel):
    id: typing.Optional[str] = None
    ws_id: typing.Optional[str] = None
    model: typing.Optional[str] = None
    rmse: typing.Optional[float] = None
    directional_accuracy: typing.Optional[float] = None
    turning_point_accuracy: typing.Optional[float] = None
    weighted_score: typing.Optional[float] = None
    no_scaling: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
