

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rule_action import RuleAction


class RulesResponseInner(UniversalBaseModel):
    """
    The core properties of the rule.
    """

    organization_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="organizationId"),
        pydantic.Field(alias="organizationId", description="The ID of the organization."),
    ] = None
    """
    The ID of the organization.
    """

    rule_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ruleId"),
        pydantic.Field(alias="ruleId", description="The ID of the rule."),
    ] = None
    """
    The ID of the rule.
    """

    rule_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ruleName"),
        pydantic.Field(
            alias="ruleName",
            description="The name of the rule. The name must be unique across all rules for the organization's policy.\nThe name can have no more than 256 characters.",
        ),
    ] = None
    """
    The name of the rule. The name must be unique across all rules for the organization's policy.
    The name can have no more than 256 characters.
    """

    rule_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ruleDescription"),
        pydantic.Field(
            alias="ruleDescription",
            description="The meaningful information about the rule. The description can have no more than 256 characters.",
        ),
    ] = None
    """
    The meaningful information about the rule. The description can have no more than 256 characters.
    """

    rule_action: typing_extensions.Annotated[
        typing.Optional[RuleAction], FieldMetadata(alias="ruleAction"), pydantic.Field(alias="ruleAction")
    ] = None
    rule_priority: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rulePriority"),
        pydantic.Field(
            alias="rulePriority",
            description="The positive integer that represents the priority of the rule.\nThe priority is unique across all rules on the policy for the organization.",
        ),
    ] = None
    """
    The positive integer that represents the priority of the rule.
    The priority is unique across all rules on the policy for the organization.
    """

    rule_is_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ruleIsDefault"),
        pydantic.Field(alias="ruleIsDefault", description="Specifies whether the rule is the default rule."),
    ] = None
    """
    Specifies whether the rule is the default rule.
    """

    rule_is_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ruleIsEnabled"),
        pydantic.Field(alias="ruleIsEnabled", description="Specifies whether the rule is enabled."),
    ] = None
    """
    Specifies whether the rule is enabled.
    """

    modified_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifiedBy"),
        pydantic.Field(
            alias="modifiedBy",
            description="A string that includes the organization ID and user ID for the account that modified the access rule.",
        ),
    ] = None
    """
    A string that includes the organization ID and user ID for the account that modified the access rule.
    """

    modified_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifiedAt"),
        pydantic.Field(alias="modifiedAt", description="The date and time that the rule was modified."),
    ] = None
    """
    The date and time that the rule was modified.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date and time that the rule was created."),
    ] = None
    """
    The date and time that the rule was created.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
