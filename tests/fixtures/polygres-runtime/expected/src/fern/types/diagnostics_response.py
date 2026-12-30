

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .diagnostic_check import DiagnosticCheck
from .diagnostics_response_overall_status import DiagnosticsResponseOverallStatus
from .recommended_action import RecommendedAction


class DiagnosticsResponse(UniversalBaseModel):
    checked_at: dt.datetime
    checks: typing.List[DiagnosticCheck]
    collection_id: str
    collection_name: str
    overall_status: DiagnosticsResponseOverallStatus
    recommended_actions: typing.List[RecommendedAction]
    request_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
