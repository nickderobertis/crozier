

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .settings_identity_provider import SettingsIdentityProvider


class Settings(UniversalBaseModel):
    grant_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="grantTypes"), pydantic.Field(alias="grantTypes")
    ] = None
    scopes: typing.Optional[typing.List[str]] = None
    application_sharing_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="applicationSharingEnabled"),
        pydantic.Field(alias="applicationSharingEnabled"),
    ] = None
    map_existing_auth_apps: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="mapExistingAuthApps"), pydantic.Field(alias="mapExistingAuthApps")
    ] = None
    api_gateway_endpoint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiGatewayEndpoint"), pydantic.Field(alias="apiGatewayEndpoint")
    ] = None
    monetization_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="monetizationEnabled"), pydantic.Field(alias="monetizationEnabled")
    ] = None
    recommendation_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="recommendationEnabled"),
        pydantic.Field(alias="recommendationEnabled"),
    ] = None
    is_unlimited_tier_paid: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsUnlimitedTierPaid"), pydantic.Field(alias="IsUnlimitedTierPaid")
    ] = None
    identity_provider: typing_extensions.Annotated[
        typing.Optional[SettingsIdentityProvider],
        FieldMetadata(alias="identityProvider"),
        pydantic.Field(alias="identityProvider"),
    ] = None
    is_anonymous_mode_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsAnonymousModeEnabled"),
        pydantic.Field(alias="IsAnonymousModeEnabled"),
    ] = None
    is_password_change_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsPasswordChangeEnabled"),
        pydantic.Field(alias="IsPasswordChangeEnabled"),
    ] = None
    user_store_password_pattern: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userStorePasswordPattern"),
        pydantic.Field(
            alias="userStorePasswordPattern", description="The 'PasswordJavaRegEx' cofigured in the UserStoreManager"
        ),
    ] = None
    """
    The 'PasswordJavaRegEx' cofigured in the UserStoreManager
    """

    password_policy_pattern: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="passwordPolicyPattern"),
        pydantic.Field(
            alias="passwordPolicyPattern",
            description="The regex configured in the Password Policy property 'passwordPolicy.pattern'",
        ),
    ] = None
    """
    The regex configured in the Password Policy property 'passwordPolicy.pattern'
    """

    password_policy_min_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="passwordPolicyMinLength"),
        pydantic.Field(
            alias="passwordPolicyMinLength",
            description="If Password Policy Feature is enabled, the property 'passwordPolicy.min.length' is returned as the 'passwordPolicyMinLength'. If password policy is not enabled, default value -1 will be returned. And it should be noted that the regex pattern(s) returned in 'passwordPolicyPattern' and 'userStorePasswordPattern' properties too will affect the minimum password length allowed and an intersection of all conditions will be considered finally to validate the password.",
        ),
    ] = None
    """
    If Password Policy Feature is enabled, the property 'passwordPolicy.min.length' is returned as the 'passwordPolicyMinLength'. If password policy is not enabled, default value -1 will be returned. And it should be noted that the regex pattern(s) returned in 'passwordPolicyPattern' and 'userStorePasswordPattern' properties too will affect the minimum password length allowed and an intersection of all conditions will be considered finally to validate the password.
    """

    password_policy_max_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="passwordPolicyMaxLength"),
        pydantic.Field(
            alias="passwordPolicyMaxLength",
            description="If Password Policy Feature is enabled, the property 'passwordPolicy.max.length' is returned as the 'passwordPolicyMaxLength'. If password policy is not enabled, default value -1 will be returned. And it should be noted that the regex pattern(s) returned in 'passwordPolicyPattern' and 'userStorePasswordPattern' properties too will affect the maximum password length allowed and an intersection of all conditions will be considered finally to validate the password.",
        ),
    ] = None
    """
    If Password Policy Feature is enabled, the property 'passwordPolicy.max.length' is returned as the 'passwordPolicyMaxLength'. If password policy is not enabled, default value -1 will be returned. And it should be noted that the regex pattern(s) returned in 'passwordPolicyPattern' and 'userStorePasswordPattern' properties too will affect the maximum password length allowed and an intersection of all conditions will be considered finally to validate the password.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
