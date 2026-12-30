

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebhookRentalOperatorLinkedEventData(UniversalBaseModel):
    """
    Rental operator link event payload
    """

    partner_id: str = pydantic.Field()
    """
    Gando partner id
    """

    account_id: str = pydantic.Field()
    """
    Gando rental operator account id — use as `account_id` in Partner API calls
    """

    external_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Your external id from the partner connect URL, if provided
    """

    linked_at: dt.datetime = pydantic.Field()
    """
    When the link was established (server time)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
