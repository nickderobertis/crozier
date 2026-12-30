

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .analysis_result_response import AnalysisResultResponse


class BatchAnalysisResponse(UniversalBaseModel):
    """
    Response model for batch analysis operations.
    """

    batch_id: str = pydantic.Field()
    """
    Unique identifier for the batch
    """

    completed: int = pydantic.Field()
    """
    Number of completed analyses
    """

    completed_at: typing.Optional[dt.datetime] = None
    errors: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = pydantic.Field(default=None)
    """
    Error details for failed analyses
    """

    failed: int = pydantic.Field()
    """
    Number of failed analyses
    """

    results: typing.Optional[typing.List[AnalysisResultResponse]] = pydantic.Field(default=None)
    """
    Completed analysis results
    """

    started_at: dt.datetime
    status: str = pydantic.Field()
    """
    Batch processing status
    """

    total_drawings: int = pydantic.Field()
    """
    Total number of drawings to analyze
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
