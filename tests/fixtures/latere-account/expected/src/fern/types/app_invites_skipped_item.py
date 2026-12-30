

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_invites_skipped_item_reason import AppInvitesSkippedItemReason


class AppInvitesSkippedItem(UniversalBaseModel):
    email: str
    reason: AppInvitesSkippedItemReason = pydantic.Field()
    """
    `self`: the caller's own address. `listed`: the address is on the list already, or named twice.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
