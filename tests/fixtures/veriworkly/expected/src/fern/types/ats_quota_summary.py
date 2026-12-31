

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_quota_summary_extract import AtsQuotaSummaryExtract
from .ats_quota_summary_pricing import AtsQuotaSummaryPricing
from .ats_quota_summary_tier import AtsQuotaSummaryTier


class AtsQuotaSummary(UniversalBaseModel):
    tier: typing.Optional[AtsQuotaSummaryTier] = None
    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    1 for anonymous callers per 48h window, 2 for free logged-in users per 24h window, 300 for subscribers per billing period.
    """

    used: typing.Optional[int] = None
    remaining: typing.Optional[int] = None
    resets_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="resetsAt"), pydantic.Field(alias="resetsAt")
    ] = None
    can_convert_resume: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canConvertResume"),
        pydantic.Field(
            alias="canConvertResume",
            description="True only for active AI Credits / Bundle subscribers — gates access to /ats/convert-resume.",
        ),
    ] = None
    """
    True only for active AI Credits / Bundle subscribers — gates access to /ats/convert-resume.
    """

    pricing: typing.Optional[AtsQuotaSummaryPricing] = None
    extract: typing.Optional[AtsQuotaSummaryExtract] = pydantic.Field(default=None)
    """
    Separate budget for resume file uploads (POST /ats/extract) — does not share the scan quota above.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
