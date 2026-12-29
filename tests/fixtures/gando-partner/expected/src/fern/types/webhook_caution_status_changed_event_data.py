

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .webhook_caution_status_changed_event_data_client import WebhookCautionStatusChangedEventDataClient
from .webhook_caution_status_changed_event_data_partner_context import (
    WebhookCautionStatusChangedEventDataPartnerContext,
)
from .webhook_caution_status_changed_event_data_previous_status import (
    WebhookCautionStatusChangedEventDataPreviousStatus,
)
from .webhook_caution_status_changed_event_data_status import WebhookCautionStatusChangedEventDataStatus


class WebhookCautionStatusChangedEventData(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Deposit unique identifier
    """

    reference: str = pydantic.Field()
    """
    Deposit reference (for reconciliation)
    """

    rental_contract: typing.Optional[str] = pydantic.Field(default=None)
    """
    Rental contract reference set by the rental operator, if any
    """

    status: WebhookCautionStatusChangedEventDataStatus = pydantic.Field()
    """
    New deposit status
    """

    previous_status: WebhookCautionStatusChangedEventDataPreviousStatus = pydantic.Field()
    """
    Previous deposit status
    """

    amount_cents: int = pydantic.Field()
    """
    Deposit amount in cents
    """

    contract_start_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Contract start date (ISO 8601), when available
    """

    contract_end_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Contract end date (ISO 8601), when available
    """

    client: typing.Optional[WebhookCautionStatusChangedEventDataClient] = pydantic.Field(default=None)
    """
    Client information if a client is attached to the deposit
    """

    partner_context: typing.Optional[WebhookCautionStatusChangedEventDataPartnerContext] = pydantic.Field(default=None)
    """
    Partner context for cautions created through Partner API Key flow. Present only for partner-linked cautions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
