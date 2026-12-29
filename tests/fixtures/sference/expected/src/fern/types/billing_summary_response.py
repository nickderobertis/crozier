

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .billing_model_summary import BillingModelSummary
from .billing_summary import BillingSummary


class BillingSummaryResponse(UniversalBaseModel):
    summary: BillingSummary
    by_model: typing.List[BillingModelSummary]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
