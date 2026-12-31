

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StripeWebhookResponse(UniversalBaseModel):
    """
    Result of accepting a Stripe webhook event.
    """

    status: str
    event_id: str
    event_type: str
    object_id: typing.Optional[str] = None
    payment_intent_id: typing.Optional[str] = None
    duplicate: bool = pydantic.Field()
    """
    True when this Stripe event id was already recorded.
    """

    processed: bool = pydantic.Field()
    """
    True when this request inserted a new event record.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
