

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .charge_failure_reason import ChargeFailureReason
from .charge_rail import ChargeRail
from .charge_status import ChargeStatus
from .dispute import Dispute
from .refund import Refund
from .three_d_secure_result import ThreeDSecureResult


class Charge(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique charge identifier
    """

    amount: int = pydantic.Field()
    """
    Charge amount in smallest currency unit
    """

    amount_captured: typing.Optional[int] = pydantic.Field(default=None)
    """
    Amount actually captured (may differ for partial captures)
    """

    amount_refunded: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total amount refunded
    """

    currency: str
    status: ChargeStatus = pydantic.Field()
    """
    Charge lifecycle:
    - `pending` — Created, not yet submitted to payment network
    - `processing` — Submitted, awaiting network response
    - `authorized` — Authorized (manual capture only)
    - `succeeded` — Payment completed
    - `failed` — Payment declined or errored
    - `canceled` — Canceled before settlement
    - `disputed` — Chargeback or inquiry received
    """

    rail: typing.Optional[ChargeRail] = None
    payment_method_id: typing.Optional[str] = None
    customer_id: typing.Optional[str] = None
    description: typing.Optional[str] = None
    failure_reason: typing.Optional[ChargeFailureReason] = pydantic.Field(default=None)
    """
    Present only when `status` is `failed`. Structure depends on payment rail.
    """

    three_d_secure: typing.Optional[ThreeDSecureResult] = None
    metadata: typing.Optional[typing.Dict[str, str]] = None
    refunds: typing.Optional[typing.List[Refund]] = pydantic.Field(default=None)
    """
    List of refunds issued against this charge
    """

    dispute: typing.Optional[Dispute] = None
    created_at: dt.datetime
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
