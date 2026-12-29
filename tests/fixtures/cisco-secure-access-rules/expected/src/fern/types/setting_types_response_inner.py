

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .setting_name import SettingName
from .setting_types_response_inner_type_description import SettingTypesResponseInnerTypeDescription
from .setting_types_response_inner_type_name import SettingTypesResponseInnerTypeName


class SettingTypesResponseInner(UniversalBaseModel):
    service_scopes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="serviceScopes"),
        pydantic.Field(
            alias="serviceScopes", description="The list of services that are related to the policy setting type."
        ),
    ] = None
    """
    The list of services that are related to the policy setting type.
    """

    setting_for_rulesets: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="settingForRulesets"),
        pydantic.Field(alias="settingForRulesets", description="Specify whether the setting is for the rulesets."),
    ] = None
    """
    Specify whether the setting is for the rulesets.
    """

    setting_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="settingId"),
        pydantic.Field(alias="settingId", description="The ID of the setting."),
    ] = None
    """
    The ID of the setting.
    """

    setting_name: typing_extensions.Annotated[
        typing.Optional[SettingName], FieldMetadata(alias="settingName"), pydantic.Field(alias="settingName")
    ] = None
    type_description: typing_extensions.Annotated[
        typing.Optional[SettingTypesResponseInnerTypeDescription],
        FieldMetadata(alias="typeDescription"),
        pydantic.Field(alias="typeDescription", description="The type of the setting description."),
    ] = None
    """
    The type of the setting description.
    """

    type_name: typing_extensions.Annotated[
        typing.Optional[SettingTypesResponseInnerTypeName],
        FieldMetadata(alias="typeName"),
        pydantic.Field(alias="typeName", description="The type of the setting name."),
    ] = None
    """
    The type of the setting name.
    """

    type_default_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="typeDefaultValue"),
        pydantic.Field(alias="typeDefaultValue", description="Specifiy whether the setting has the default value."),
    ] = None
    """
    Specifiy whether the setting has the default value.
    """

    setting_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="settingDescription"),
        pydantic.Field(alias="settingDescription", description="The description of the access rule setting."),
    ] = None
    """
    The description of the access rule setting.
    """

    type_validation_regex: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeValidationRegex"),
        pydantic.Field(alias="typeValidationRegex", description="The regex pattern for validating the type."),
    ] = None
    """
    The regex pattern for validating the type.
    """

    setting_for_rules: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="settingForRules"),
        pydantic.Field(alias="settingForRules", description="Specify whether the setting is for the rules."),
    ] = None
    """
    Specify whether the setting is for the rules.
    """

    setting_for_organizations: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="settingForOrganizations"),
        pydantic.Field(
            alias="settingForOrganizations", description="Specify whether the setting is for the organization."
        ),
    ] = None
    """
    Specify whether the setting is for the organization.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
