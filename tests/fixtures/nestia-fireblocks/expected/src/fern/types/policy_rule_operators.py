

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_rule_operators_wildcard import PolicyRuleOperatorsWildcard


class PolicyRuleOperators(UniversalBaseModel):
    """
    Defines users/groups who can initiate the type of transaction to which the rule applies.
    """

    wildcard: typing.Optional[PolicyRuleOperatorsWildcard] = pydantic.Field(default=None)
    """
    If used then this property should appear as the only child property
    * "*" - All users are allowed
    """

    users: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Set of users ids
    """

    users_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="usersGroups"),
        pydantic.Field(alias="usersGroups", description="Set of group ids"),
    ] = None
    """
    Set of group ids
    """

    services: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    set of services to initiate transactions
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
