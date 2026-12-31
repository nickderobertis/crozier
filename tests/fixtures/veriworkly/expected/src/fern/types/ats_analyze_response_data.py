

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_ai_insights import AtsAiInsights
from .ats_analyze_response_data_ai_status import AtsAnalyzeResponseDataAiStatus
from .ats_quota_summary import AtsQuotaSummary
from .ats_report import AtsReport


class AtsAnalyzeResponseData(UniversalBaseModel):
    """
    AI insights are drawn from the same shared ATS scan-quota bucket consumed by `/ats/check` —
    there is only one ATS quota, not separate "scan" and "AI" allowances.
    """

    report: typing.Optional[AtsReport] = None
    ai: typing.Optional[AtsAiInsights] = None
    ai_status: typing_extensions.Annotated[
        typing.Optional[AtsAnalyzeResponseDataAiStatus],
        FieldMetadata(alias="aiStatus"),
        pydantic.Field(
            alias="aiStatus",
            description="`unavailable` means no model could be routed for this request — a server-side\nconfiguration problem, not a bad request. The deterministic report is still returned,\n`ai` is null, no credits are charged, and the scan quota unit is refunded, so\n`quota` reflects the balance after the refund.",
        ),
    ] = None
    """
    `unavailable` means no model could be routed for this request — a server-side
    configuration problem, not a bad request. The deterministic report is still returned,
    `ai` is null, no credits are charged, and the scan quota unit is refunded, so
    `quota` reflects the balance after the refund.
    """

    credits_spent: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="creditsSpent"), pydantic.Field(alias="creditsSpent")
    ] = None
    quota: typing.Optional[AtsQuotaSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
