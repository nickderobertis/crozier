

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .refund_status import RefundStatus


class Refund(UniversalBaseModel):
    id: typing.Optional[str] = None
    charge_id: typing.Optional[str] = None
    amount: typing.Optional[int] = None
    currency: typing.Optional[str] = None
    status: typing.Optional[RefundStatus] = None
    reason: typing.Optional[str] = None
    failure_reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present only when status is `failed`
    """

    created_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
