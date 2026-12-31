

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .relay_withdrawal_result_status import RelayWithdrawalResultStatus


class RelayWithdrawalResult(UniversalBaseModel):
    status: RelayWithdrawalResultStatus = pydantic.Field()
    """
    `reserved` means no exact relay grant remains. `shared_active` means this publication was removed from the relay allowlist while another exact publication keeps the node tunnel connected.
    """

    remaining_grants: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
