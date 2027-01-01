

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_analyze_response_data import AtsAnalyzeResponseData


class AtsAnalyzeResponse(UniversalBaseModel):
    success: bool
    message: str
    data: AtsAnalyzeResponseData = pydantic.Field()
    """
    AI insights are drawn from the same shared ATS scan-quota bucket consumed by `/ats/check` —
    there is only one ATS quota, not separate "scan" and "AI" allowances.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
