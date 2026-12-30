

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_status_authority import PolicyStatusAuthority
from .policy_status_projection import PolicyStatusProjection


class PolicyStatus(UniversalBaseModel):
    """
    The current file authority and its rebuildable materialization.
    """

    authority: PolicyStatusAuthority
    contract_generation: int
    format: int
    loaded_at: dt.datetime
    policy_version: str
    projection: PolicyStatusProjection
    rule_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
