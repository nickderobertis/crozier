

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_method import AnalysisMethod
from .model_status import ModelStatus
from .vision_model import VisionModel


class AgeGroupModelResponse(UniversalBaseModel):
    """
    Response model for age group model information.
    """

    age_max: float
    age_min: float
    created_timestamp: dt.datetime
    id: int
    is_active: bool
    model_type: AnalysisMethod
    sample_count: int
    status: ModelStatus
    threshold: float
    vision_model: VisionModel

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
