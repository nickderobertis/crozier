

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .localization_metrics import LocalizationMetrics
from .transform import Transform


class MapLocalization(UniversalBaseModel):
    id: str
    camera_from_map_transform: Transform
    map_transform: Transform
    metrics: LocalizationMetrics

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
