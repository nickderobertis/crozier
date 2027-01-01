

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .subscription_billing_status import SubscriptionBillingStatus
from .subscription_payment_method import SubscriptionPaymentMethod


class Subscription(UniversalBaseModel):
    id: typing.Optional[int] = None
    has_active_billing_periods: typing.Optional[bool] = None
    deleted_at: typing.Optional[dt.datetime] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    subscription_id: typing.Optional[str] = None
    subscription_date: typing.Optional[dt.datetime] = None
    plan: typing.Optional[str] = None
    max_seats: typing.Optional[int] = None
    max_api_calls: typing.Optional[int] = None
    cancellation_date: typing.Optional[dt.datetime] = None
    customer_id: typing.Optional[str] = None
    billing_status: typing.Optional[SubscriptionBillingStatus] = None
    payment_method: typing.Optional[SubscriptionPaymentMethod] = None
    notes: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
