

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .scope_rule_summary import ScopeRuleSummary
from .updatable import Updatable


class ScopeRule(ScopeRuleSummary, Updatable):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
