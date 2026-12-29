

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .next_grant import NextGrant
from .top_up import TopUp
from .wallet_state import WalletState


class Wallet(UniversalBaseModel):
    bought: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the wallet has ever held credit that was bought, or given by an administrator by hand. Absent for a member of an organization.
    """

    limit_resets_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the organization's monthly limit opens again: the start of the next calendar month, UTC. Present, for every member, while the organization pays after it spends, up to a monthly limit; such a wallet reads `Exhausted` once the month's spend reaches the limit, and offers no `top_up`. A product shows this date rather than offering credit.
    """

    next_grant: typing.Optional[NextGrant] = None
    spendable_micro: typing.Optional[int] = pydantic.Field(default=None)
    """
    The credit left, in micro-USD. Absent for a member of an organization.
    """

    state: WalletState = pydantic.Field()
    """
    `Open` while the wallet has credit, `Exhausted` once it has spent it. Empty when the wallet cannot be read at the gateway now.
    """

    top_up: typing.Optional[TopUp] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
