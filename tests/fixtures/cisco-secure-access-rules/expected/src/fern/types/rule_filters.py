

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attribute_name import AttributeName
from .attribute_value import AttributeValue
from .rule_action import RuleAction
from .setting_name import SettingName
from .setting_value import SettingValue


class RuleFilters(UniversalBaseModel):
    """
    Filter the rules by the rule properties.
    **Note:** You can filter on either `ruleConditions` or the set of `sources` and `destinations` properties, but not both sets of properties.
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

    rule_is_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ruleIsEnabled"),
        pydantic.Field(alias="ruleIsEnabled", description="Specifies whether the rule is enabled."),
    ] = None
    """
    Specifies whether the rule is enabled.
    """

    rule_is_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ruleIsDefault"),
        pydantic.Field(alias="ruleIsDefault", description="Specifies whether the rule is the default rule."),
    ] = None
    """
    Specifies whether the rule is the default rule.
    """

    rule_action: typing_extensions.Annotated[
        typing.Optional[RuleAction], FieldMetadata(alias="ruleAction"), pydantic.Field(alias="ruleAction")
    ] = None
    attribute_name: typing_extensions.Annotated[
        typing.Optional[AttributeName], FieldMetadata(alias="attributeName"), pydantic.Field(alias="attributeName")
    ] = None
    attribute_value: typing_extensions.Annotated[
        typing.Optional[AttributeValue], FieldMetadata(alias="attributeValue"), pydantic.Field(alias="attributeValue")
    ] = None
    setting_name: typing_extensions.Annotated[
        typing.Optional[SettingName], FieldMetadata(alias="settingName"), pydantic.Field(alias="settingName")
    ] = None
    setting_value: typing_extensions.Annotated[
        typing.Optional[SettingValue], FieldMetadata(alias="settingValue"), pydantic.Field(alias="settingValue")
    ] = None
    rule_priority: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rulePriority"),
        pydantic.Field(
            alias="rulePriority",
            description="Filter on the priorities of the rules.\nProvide a comma-separated string of integers that correspond to the priorities of your rules.",
        ),
    ] = None
    """
    Filter on the priorities of the rules.
    Provide a comma-separated string of integers that correspond to the priorities of your rules.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
