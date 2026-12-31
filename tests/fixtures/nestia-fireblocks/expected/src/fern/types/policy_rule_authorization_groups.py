

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_rule_authorization_groups_groups_item import PolicyRuleAuthorizationGroupsGroupsItem
from .policy_rule_authorization_groups_logic import PolicyRuleAuthorizationGroupsLogic


class PolicyRuleAuthorizationGroups(UniversalBaseModel):
    """
    Defines the transaction approval terms
    """

    logic: typing.Optional[PolicyRuleAuthorizationGroupsLogic] = pydantic.Field(default=None)
    """
    * AND - requires approval of all authorization groups
    * OR - requires approval of at least one of the authorization groups
    """

    allow_operator_as_authorizer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowOperatorAsAuthorizer"),
        pydantic.Field(
            alias="allowOperatorAsAuthorizer",
            description="Defines whether the user who initiates a transaction can approve their own transaction and count toward the approval threshold for their transaction",
        ),
    ] = None
    """
    Defines whether the user who initiates a transaction can approve their own transaction and count toward the approval threshold for their transaction
    """

    groups: typing.Optional[typing.List[PolicyRuleAuthorizationGroupsGroupsItem]] = pydantic.Field(default=None)
    """
    Groups of entities which can approve the transaction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
