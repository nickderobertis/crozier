

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .security_credentials_all_authenticated_users_proto import SecurityCredentialsAllAuthenticatedUsersProto
from .security_credentials_cap_token_holder_proto import SecurityCredentialsCapTokenHolderProto
from .security_credentials_chat_proto import SecurityCredentialsChatProto
from .security_credentials_circle_proto import SecurityCredentialsCircleProto
from .security_credentials_cloud_principal_proto import SecurityCredentialsCloudPrincipalProto
from .security_credentials_contact_group_proto import SecurityCredentialsContactGroupProto
from .security_credentials_email_owner_proto import SecurityCredentialsEmailOwnerProto
from .security_credentials_event_proto import SecurityCredentialsEventProto
from .security_credentials_gaia_group_proto import SecurityCredentialsGaiaGroupProto
from .security_credentials_gaia_user_proto import SecurityCredentialsGaiaUserProto
from .security_credentials_host_proto import SecurityCredentialsHostProto
from .security_credentials_ldap_group_proto import SecurityCredentialsLdapGroupProto
from .security_credentials_ldap_user_proto import SecurityCredentialsLdapUserProto
from .security_credentials_mdb_group_proto import SecurityCredentialsMdbGroupProto
from .security_credentials_mdb_user_proto import SecurityCredentialsMdbUserProto
from .security_credentials_o_auth_consumer_proto import SecurityCredentialsOAuthConsumerProto
from .security_credentials_postini_user_proto import SecurityCredentialsPostiniUserProto
from .security_credentials_principal_proto_scope import SecurityCredentialsPrincipalProtoScope
from .security_credentials_rbac_role_proto import SecurityCredentialsRbacRoleProto
from .security_credentials_rbac_subject_proto import SecurityCredentialsRbacSubjectProto
from .security_credentials_resource_role_proto import SecurityCredentialsResourceRoleProto
from .security_credentials_signing_key_possessor_proto import SecurityCredentialsSigningKeyPossessorProto
from .security_credentials_simple_secret_holder_proto import SecurityCredentialsSimpleSecretHolderProto
from .security_credentials_social_graph_node_proto import SecurityCredentialsSocialGraphNodeProto
from .security_credentials_square_proto import SecurityCredentialsSquareProto
from .security_credentials_youtube_user_proto import SecurityCredentialsYoutubeUserProto
from .security_credentials_zwieback_session_proto import SecurityCredentialsZwiebackSessionProto


class SecurityCredentialsPrincipalProto(UniversalBaseModel):
    """
    A Principal represents something to which permissions are assigned, often but not always a user or group of some kind. It is most appropriate for use in ACLs and authorization checks. Callers should prefer to use the wrapper classes in google3/security/credentials/public/principal.h google3/java/com/google/security/credentials/Principal.java google3/security/credentials/go/principal.go unless direct proto access is essential. If you update this protocol buffer, please update the wrapper classes as well. LINT.IfChange
    """

    all_authenticated_users: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsAllAuthenticatedUsersProto],
        FieldMetadata(alias="allAuthenticatedUsers"),
        pydantic.Field(alias="allAuthenticatedUsers", description="scope = ALL_AUTHENTICATED_USERS"),
    ] = None
    """
    scope = ALL_AUTHENTICATED_USERS
    """

    cap_token_holder: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsCapTokenHolderProto],
        FieldMetadata(alias="capTokenHolder"),
        pydantic.Field(alias="capTokenHolder", description="scope = CAP_TOKEN_HOLDER"),
    ] = None
    """
    scope = CAP_TOKEN_HOLDER
    """

    chat: typing.Optional[SecurityCredentialsChatProto] = pydantic.Field(default=None)
    """
    scope = CHAT
    """

    circle: typing.Optional[SecurityCredentialsCircleProto] = pydantic.Field(default=None)
    """
    scope = CIRCLE
    """

    cloud_principal: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsCloudPrincipalProto],
        FieldMetadata(alias="cloudPrincipal"),
        pydantic.Field(alias="cloudPrincipal", description="scope = CLOUD_PRINCIPAL"),
    ] = None
    """
    scope = CLOUD_PRINCIPAL
    """

    contact_group: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsContactGroupProto],
        FieldMetadata(alias="contactGroup"),
        pydantic.Field(alias="contactGroup", description="scope = CONTACT_GROUP"),
    ] = None
    """
    scope = CONTACT_GROUP
    """

    email_owner: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsEmailOwnerProto],
        FieldMetadata(alias="emailOwner"),
        pydantic.Field(alias="emailOwner", description="scope = EMAIL_OWNER"),
    ] = None
    """
    scope = EMAIL_OWNER
    """

    event: typing.Optional[SecurityCredentialsEventProto] = pydantic.Field(default=None)
    """
    scope = EVENT
    """

    gaia_group: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsGaiaGroupProto],
        FieldMetadata(alias="gaiaGroup"),
        pydantic.Field(alias="gaiaGroup", description="scope = GAIA_GROUP"),
    ] = None
    """
    scope = GAIA_GROUP
    """

    gaia_user: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsGaiaUserProto],
        FieldMetadata(alias="gaiaUser"),
        pydantic.Field(alias="gaiaUser", description="scope = GAIA_USER"),
    ] = None
    """
    scope = GAIA_USER
    """

    host: typing.Optional[SecurityCredentialsHostProto] = pydantic.Field(default=None)
    """
    scope = HOST
    """

    ldap_group: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsLdapGroupProto],
        FieldMetadata(alias="ldapGroup"),
        pydantic.Field(alias="ldapGroup", description="scope = LDAP_GROUP"),
    ] = None
    """
    scope = LDAP_GROUP
    """

    ldap_user: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsLdapUserProto],
        FieldMetadata(alias="ldapUser"),
        pydantic.Field(alias="ldapUser", description="scope = LDAP_USER"),
    ] = None
    """
    scope = LDAP_USER
    """

    mdb_group: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsMdbGroupProto],
        FieldMetadata(alias="mdbGroup"),
        pydantic.Field(alias="mdbGroup", description="scope = MDB_GROUP"),
    ] = None
    """
    scope = MDB_GROUP
    """

    mdb_user: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsMdbUserProto],
        FieldMetadata(alias="mdbUser"),
        pydantic.Field(alias="mdbUser", description="scope = MDB_USER"),
    ] = None
    """
    scope = MDB_USER
    """

    oauth_consumer: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsOAuthConsumerProto],
        FieldMetadata(alias="oauthConsumer"),
        pydantic.Field(alias="oauthConsumer", description="scope = OAUTH_CONSUMER;"),
    ] = None
    """
    scope = OAUTH_CONSUMER;
    """

    postini_user: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsPostiniUserProto],
        FieldMetadata(alias="postiniUser"),
        pydantic.Field(alias="postiniUser", description="scope = POSTINI_USER"),
    ] = None
    """
    scope = POSTINI_USER
    """

    rbac_role: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsRbacRoleProto],
        FieldMetadata(alias="rbacRole"),
        pydantic.Field(alias="rbacRole", description="scope = RBAC_ROLE"),
    ] = None
    """
    scope = RBAC_ROLE
    """

    rbac_subject: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsRbacSubjectProto],
        FieldMetadata(alias="rbacSubject"),
        pydantic.Field(alias="rbacSubject", description="scope = RBAC_SUBJECT"),
    ] = None
    """
    scope = RBAC_SUBJECT
    """

    resource_role: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsResourceRoleProto],
        FieldMetadata(alias="resourceRole"),
        pydantic.Field(alias="resourceRole", description="scope = RESOURCE_ROLE"),
    ] = None
    """
    scope = RESOURCE_ROLE
    """

    scope: typing.Optional[SecurityCredentialsPrincipalProtoScope] = pydantic.Field(default=None)
    """
    This is only optional because required enums cannot be extended. Currently required.
    """

    signing_key_possessor: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsSigningKeyPossessorProto],
        FieldMetadata(alias="signingKeyPossessor"),
        pydantic.Field(alias="signingKeyPossessor", description="scope = SIGNING_KEY_POSSESSOR"),
    ] = None
    """
    scope = SIGNING_KEY_POSSESSOR
    """

    simple_secret_holder: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsSimpleSecretHolderProto],
        FieldMetadata(alias="simpleSecretHolder"),
        pydantic.Field(alias="simpleSecretHolder", description="scope = SIMPLE_SECRET_HOLDER"),
    ] = None
    """
    scope = SIMPLE_SECRET_HOLDER
    """

    social_graph_node: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsSocialGraphNodeProto],
        FieldMetadata(alias="socialGraphNode"),
        pydantic.Field(alias="socialGraphNode", description="scope = SOCIAL_GRAPH_NODE"),
    ] = None
    """
    scope = SOCIAL_GRAPH_NODE
    """

    square: typing.Optional[SecurityCredentialsSquareProto] = pydantic.Field(default=None)
    """
    scope = SQUARE
    """

    youtube_user: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsYoutubeUserProto],
        FieldMetadata(alias="youtubeUser"),
        pydantic.Field(alias="youtubeUser", description="scope = YOUTUBE_USER"),
    ] = None
    """
    scope = YOUTUBE_USER
    """

    zwieback_session: typing_extensions.Annotated[
        typing.Optional[SecurityCredentialsZwiebackSessionProto],
        FieldMetadata(alias="zwiebackSession"),
        pydantic.Field(alias="zwiebackSession", description="scope = ZWIEBACK_SESSION"),
    ] = None
    """
    scope = ZWIEBACK_SESSION
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
