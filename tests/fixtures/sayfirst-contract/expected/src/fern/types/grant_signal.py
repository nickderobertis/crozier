

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .grant_signal_kind import GrantSignalKind
from .grant_signal_reason import GrantSignalReason


class GrantSignal(UniversalBaseModel):
    """
    A heartbeat or terminal change for one issued grant.
    """

    at: dt.datetime
    contract_generation: int
    grant_id: str
    kind: GrantSignalKind
    policy_version: str
    reason: typing.Optional[GrantSignalReason] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
