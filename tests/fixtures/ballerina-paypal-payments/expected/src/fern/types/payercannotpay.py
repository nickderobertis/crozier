

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payercannotpay_description import PayercannotpayDescription
from .payercannotpay_issue import PayercannotpayIssue


class Payercannotpay(UniversalBaseModel):
    issue: typing.Optional[PayercannotpayIssue] = None
    description: typing.Optional[PayercannotpayDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
