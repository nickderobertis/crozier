

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .anomaly_analysis_response import AnomalyAnalysisResponse
from .comparison_example_response import ComparisonExampleResponse
from .drawing_response import DrawingResponse
from .interpretability_response import InterpretabilityResponse


class AnalysisResultResponse(UniversalBaseModel):
    """
    Complete analysis result including drawing, analysis, and interpretability.
    """

    analysis: AnomalyAnalysisResponse
    comparison_examples: typing.Optional[typing.List[ComparisonExampleResponse]] = pydantic.Field(default=None)
    """
    Similar normal examples from the same age group
    """

    drawing: DrawingResponse
    interpretability: typing.Optional[InterpretabilityResponse] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
