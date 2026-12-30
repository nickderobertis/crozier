

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_method import AnalysisMethod
from .vision_model import VisionModel


class AnomalyAnalysisResponse(UniversalBaseModel):
    """
    Response model for anomaly analysis results.
    """

    age_group: str = pydantic.Field()
    """
    Age group used for analysis
    """

    analysis_timestamp: dt.datetime
    anomaly_score: float = pydantic.Field()
    """
    Raw anomaly score
    """

    confidence: float = pydantic.Field()
    """
    Confidence in the anomaly decision
    """

    drawing_id: int
    id: int
    is_anomaly: bool = pydantic.Field()
    """
    Whether the drawing is flagged as anomalous
    """

    method_used: AnalysisMethod = pydantic.Field()
    """
    Analysis method used
    """

    normalized_score: float = pydantic.Field()
    """
    Normalized anomaly score (0-100 scale: 0=no anomaly, 100=maximal anomaly)
    """

    vision_model: VisionModel = pydantic.Field()
    """
    Vision model used
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
