

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verify_invoice_bundle_response_issues_item import VerifyInvoiceBundleResponseIssuesItem


class VerifyInvoiceBundleResponse(UniversalBaseModel):
    valid: bool
    bundle_hash: str
    quote_hash: str
    deal_hash: str
    expected_requester_id: typing.Optional[str] = None
    issues: typing.List[VerifyInvoiceBundleResponseIssuesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
