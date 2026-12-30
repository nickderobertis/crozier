

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deposits_create_response_data_status import DepositsCreateResponseDataStatus


class DepositsCreateResponseData(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Deposit unique identifier
    """

    reference: str = pydantic.Field()
    """
    Human-readable deposit reference (e.g. GAN-XXXX)
    """

    status: DepositsCreateResponseDataStatus = pydantic.Field()
    """
    Status of the caution: pending (waiting for next step), incomplete (client journey not finished), active (payment authorized), processing (being processed), captured (payment captured), close (caution closed by natural expiration / end of contract), cancelled (caution cancelled manually before activation or while active), payment_issue (payment issue at fee payment), capture_issue (capture/recovery issue)
    """

    deposit_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tenant checkout URL when `inline_redirect` was true on create
    """

    amount: float = pydantic.Field()
    """
    Deposit amount in euros
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp (ISO 8601)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
