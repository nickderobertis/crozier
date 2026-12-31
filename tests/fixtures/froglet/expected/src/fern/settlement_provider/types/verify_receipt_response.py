

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verify_receipt_response_issues_item import VerifyReceiptResponseIssuesItem


class VerifyReceiptResponse(UniversalBaseModel):
    valid: bool
    issues: typing.Optional[typing.List[VerifyReceiptResponseIssuesItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
