

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .grant_conditions import GrantConditions


class Grant(UniversalBaseModel):
    """
    A decision cached under exact conditions for a bounded lifetime.
    """

    conditions: GrantConditions
    decision_ref: str
    expires_at: dt.datetime
    grant_id: str
    heartbeat_seconds: int
    issued_at: dt.datetime
    lifetime_seconds: int
    policy_version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
