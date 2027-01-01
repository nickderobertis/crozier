

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .scope_rule_applicability import ScopeRuleApplicability
from .scope_rule_inclusion import ScopeRuleInclusion
from .uid import Uid
from .web_rule import WebRule


class ScopeRuleSummary(UniversalBaseModel):
    """
    Part of the scope of an asset that is included/excluded from a specific activity.
    """

    uid: typing.Optional[Uid] = None
    rule: WebRule = pydantic.Field()
    """
    A textual definition of the scope rule. Format will vary by assetType.
    """

    scope: ScopeRuleInclusion
    applies_to: typing_extensions.Annotated[
        ScopeRuleApplicability, FieldMetadata(alias="appliesTo"), pydantic.Field(alias="appliesTo")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
