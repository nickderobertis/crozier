

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ldap_ldap_security_type import LdapLdapSecurityType
from .ldap_style import LdapStyle


class Ldap(UniversalBaseModel):
    filtergroup: typing.Optional[typing.List[str]] = None
    url: typing.Optional[str] = None
    userstring: typing.Optional[str] = None
    updateinterval: typing.Optional[int] = None
    groupprefix: typing.Optional[str] = None
    group_name_extractor_regex: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupNameExtractorRegex"),
        pydantic.Field(alias="groupNameExtractorRegex"),
    ] = None
    style: typing.Optional[LdapStyle] = None
    ldap_security_type: typing_extensions.Annotated[
        typing.Optional[LdapLdapSecurityType],
        FieldMetadata(alias="ldapSecurityType"),
        pydantic.Field(alias="ldapSecurityType"),
    ] = None
    service_account_dn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serviceAccountDN"), pydantic.Field(alias="serviceAccountDN")
    ] = None
    service_account_credential: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccountCredential"),
        pydantic.Field(alias="serviceAccountCredential"),
    ] = None
    group_object_class: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="groupObjectClass"), pydantic.Field(alias="groupObjectClass")
    ] = None
    user_object_class: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userObjectClass"), pydantic.Field(alias="userObjectClass")
    ] = None
    group_base_rdn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="groupBaseRDN"), pydantic.Field(alias="groupBaseRDN")
    ] = None
    user_base_rdn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userBaseRDN"), pydantic.Field(alias="userBaseRDN")
    ] = None
    x509groups: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509Groups"), pydantic.Field(alias="x509Groups")
    ] = None
    x509add_anonymous: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="x509AddAnonymous"), pydantic.Field(alias="x509AddAnonymous")
    ] = None
    match_group_in_chain: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="matchGroupInChain"), pydantic.Field(alias="matchGroupInChain")
    ] = None
    nested_group_lookup: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="nestedGroupLookup"), pydantic.Field(alias="nestedGroupLookup")
    ] = None
    post_mission_events_as_public: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="postMissionEventsAsPublic"),
        pydantic.Field(alias="postMissionEventsAsPublic"),
    ] = None
    ldaps_truststore: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ldapsTruststore"), pydantic.Field(alias="ldapsTruststore")
    ] = None
    ldaps_truststore_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ldapsTruststoreFile"), pydantic.Field(alias="ldapsTruststoreFile")
    ] = None
    ldaps_truststore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ldapsTruststorePass"), pydantic.Field(alias="ldapsTruststorePass")
    ] = None
    read_only_group: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="readOnlyGroup"), pydantic.Field(alias="readOnlyGroup")
    ] = None
    read_group_suffix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="readGroupSuffix"), pydantic.Field(alias="readGroupSuffix")
    ] = None
    write_group_suffix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="writeGroupSuffix"), pydantic.Field(alias="writeGroupSuffix")
    ] = None
    login_with_email: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="loginWithEmail"), pydantic.Field(alias="loginWithEmail")
    ] = None
    callsign_attribute: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="callsignAttribute"), pydantic.Field(alias="callsignAttribute")
    ] = None
    color_attribute: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="colorAttribute"), pydantic.Field(alias="colorAttribute")
    ] = None
    role_attribute: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="roleAttribute"), pydantic.Field(alias="roleAttribute")
    ] = None
    enable_connection_pool: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableConnectionPool"), pydantic.Field(alias="enableConnectionPool")
    ] = None
    connection_pool_timeout: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="connectionPoolTimeout"),
        pydantic.Field(alias="connectionPoolTimeout"),
    ] = None
    dn_attribute_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dnAttributeName"), pydantic.Field(alias="dnAttributeName")
    ] = None
    name_attr: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nameAttr"), pydantic.Field(alias="nameAttr")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
