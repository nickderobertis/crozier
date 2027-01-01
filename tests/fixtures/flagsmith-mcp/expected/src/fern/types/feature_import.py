

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_import_strategy_enum import FeatureImportStrategyEnum
from .status_enum import StatusEnum


class FeatureImport(UniversalBaseModel):
    id: typing.Optional[int] = None
    environment_id: typing.Optional[int] = None
    strategy: FeatureImportStrategyEnum
    status: typing.Optional[StatusEnum] = None
    created_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
