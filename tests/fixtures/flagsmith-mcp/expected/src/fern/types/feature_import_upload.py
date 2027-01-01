

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_import_upload_strategy_enum import FeatureImportUploadStrategyEnum


class FeatureImportUpload(UniversalBaseModel):
    file: str
    strategy: FeatureImportUploadStrategyEnum

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
