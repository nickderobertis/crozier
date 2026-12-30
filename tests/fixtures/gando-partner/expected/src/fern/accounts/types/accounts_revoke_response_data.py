

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accounts_revoke_response_data_status import AccountsRevokeResponseDataStatus


class AccountsRevokeResponseData(UniversalBaseModel):
    status: AccountsRevokeResponseDataStatus = pydantic.Field()
    """
    Link status after revocation
    """

    revoked_at: dt.datetime = pydantic.Field()
    """
    ISO 8601 timestamp when the link was revoked
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
