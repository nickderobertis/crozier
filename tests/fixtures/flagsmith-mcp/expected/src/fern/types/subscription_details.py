

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .subscription_details_payment_source import SubscriptionDetailsPaymentSource


class SubscriptionDetails(UniversalBaseModel):
    max_seats: int
    max_api_calls: int
    max_projects: typing.Optional[int] = None
    payment_source: SubscriptionDetailsPaymentSource
    chargebee_email: str
    feature_history_visibility_days: typing.Optional[int] = None
    audit_log_visibility_days: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
