

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_quota_summary_pricing_analysis_credits import AtsQuotaSummaryPricingAnalysisCredits
from .ats_quota_summary_pricing_job_url_analysis_credits import AtsQuotaSummaryPricingJobUrlAnalysisCredits


class AtsQuotaSummaryPricing(UniversalBaseModel):
    analysis_credits: typing_extensions.Annotated[
        typing.Optional[AtsQuotaSummaryPricingAnalysisCredits],
        FieldMetadata(alias="analysisCredits"),
        pydantic.Field(alias="analysisCredits"),
    ] = None
    job_url_analysis_credits: typing_extensions.Annotated[
        typing.Optional[AtsQuotaSummaryPricingJobUrlAnalysisCredits],
        FieldMetadata(alias="jobUrlAnalysisCredits"),
        pydantic.Field(alias="jobUrlAnalysisCredits"),
    ] = None
    resume_conversion_credits: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="resumeConversionCredits"),
        pydantic.Field(alias="resumeConversionCredits"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
