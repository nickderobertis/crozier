

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .age_grouping_strategy import AgeGroupingStrategy
from .analysis_method import AnalysisMethod
from .vision_model import VisionModel


class SystemConfigurationResponse(UniversalBaseModel):
    """
    Response model for system configuration.
    """

    age_grouping_strategy: AgeGroupingStrategy
    anomaly_detection_method: AnalysisMethod
    max_age_group_span: float
    min_samples_per_group: int
    threshold_percentile: float
    vision_model: VisionModel

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
