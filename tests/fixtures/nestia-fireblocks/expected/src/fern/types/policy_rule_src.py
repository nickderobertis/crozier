

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .policy_rule_src_ids_item_item import PolicyRuleSrcIdsItemItem


class PolicyRuleSrc(UniversalBaseModel):
    """
    Defines source accounts the rule allows transfers to originate from
    """

    ids: typing.Optional[typing.List[typing.List[PolicyRuleSrcIdsItemItem]]] = pydantic.Field(default=None)
    """
    A set of ids
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
