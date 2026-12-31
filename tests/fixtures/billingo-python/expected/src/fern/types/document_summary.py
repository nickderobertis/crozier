

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .document_vat_rate_summary import DocumentVatRateSummary


class DocumentSummary(UniversalBaseModel):
    net_amount: typing.Optional[float] = None
    net_amount_local: typing.Optional[float] = None
    gross_amount_local: typing.Optional[float] = None
    vat_amount: typing.Optional[float] = None
    vat_amount_local: typing.Optional[float] = None
    vat_rate_summary: typing.Optional[typing.List[DocumentVatRateSummary]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
