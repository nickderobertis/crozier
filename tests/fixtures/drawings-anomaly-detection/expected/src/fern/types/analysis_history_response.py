

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .anomaly_analysis_response import AnomalyAnalysisResponse


class AnalysisHistoryResponse(UniversalBaseModel):
    """
    Response model for analysis history of a drawing.
    """

    analyses: typing.List[AnomalyAnalysisResponse]
    drawing_id: int
    total_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
