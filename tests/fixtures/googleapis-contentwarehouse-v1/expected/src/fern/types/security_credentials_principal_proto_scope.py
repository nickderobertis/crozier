

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SecurityCredentialsPrincipalProtoScope(enum.StrEnum):
    """
    This is only optional because required enums cannot be extended. Currently required.
    """

    INVALID = "INVALID"
    GAIA_USER = "GAIA_USER"
    GAIA_GROUP = "GAIA_GROUP"
    LDAP_USER = "LDAP_USER"
    LDAP_GROUP = "LDAP_GROUP"
    MDB_USER = "MDB_USER"
    MDB_GROUP = "MDB_GROUP"
    POSTINI_USER = "POSTINI_USER"
    CONTACT_GROUP = "CONTACT_GROUP"
    SIMPLE_SECRET_HOLDER = "SIMPLE_SECRET_HOLDER"
    SIGNING_KEY_POSSESSOR = "SIGNING_KEY_POSSESSOR"
    ALL_AUTHENTICATED_USERS = "ALL_AUTHENTICATED_USERS"
    OAUTH_CONSUMER = "OAUTH_CONSUMER"
    HOST = "HOST"
    SOCIAL_GRAPH_NODE = "SOCIAL_GRAPH_NODE"
    EMAIL_OWNER = "EMAIL_OWNER"
    CAP_TOKEN_HOLDER = "CAP_TOKEN_HOLDER"
    CIRCLE = "CIRCLE"
    SQUARE = "SQUARE"
    EVENT = "EVENT"
    RESOURCE_ROLE = "RESOURCE_ROLE"
    CHAT = "CHAT"
    YOUTUBE_USER = "YOUTUBE_USER"
    UNUSED_ZWIEBACK_SESSION = "UNUSED_ZWIEBACK_SESSION"
    ZWIEBACK_SESSION = "ZWIEBACK_SESSION"
    RBAC_ROLE = "RBAC_ROLE"
    RBAC_SUBJECT = "RBAC_SUBJECT"
    CLOUD_PRINCIPAL = "CLOUD_PRINCIPAL"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        gaia_user: typing.Callable[[], T_Result],
        gaia_group: typing.Callable[[], T_Result],
        ldap_user: typing.Callable[[], T_Result],
        ldap_group: typing.Callable[[], T_Result],
        mdb_user: typing.Callable[[], T_Result],
        mdb_group: typing.Callable[[], T_Result],
        postini_user: typing.Callable[[], T_Result],
        contact_group: typing.Callable[[], T_Result],
        simple_secret_holder: typing.Callable[[], T_Result],
        signing_key_possessor: typing.Callable[[], T_Result],
        all_authenticated_users: typing.Callable[[], T_Result],
        oauth_consumer: typing.Callable[[], T_Result],
        host: typing.Callable[[], T_Result],
        social_graph_node: typing.Callable[[], T_Result],
        email_owner: typing.Callable[[], T_Result],
        cap_token_holder: typing.Callable[[], T_Result],
        circle: typing.Callable[[], T_Result],
        square: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
        resource_role: typing.Callable[[], T_Result],
        chat: typing.Callable[[], T_Result],
        youtube_user: typing.Callable[[], T_Result],
        unused_zwieback_session: typing.Callable[[], T_Result],
        zwieback_session: typing.Callable[[], T_Result],
        rbac_role: typing.Callable[[], T_Result],
        rbac_subject: typing.Callable[[], T_Result],
        cloud_principal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SecurityCredentialsPrincipalProtoScope.INVALID:
            return invalid()
        if self is SecurityCredentialsPrincipalProtoScope.GAIA_USER:
            return gaia_user()
        if self is SecurityCredentialsPrincipalProtoScope.GAIA_GROUP:
            return gaia_group()
        if self is SecurityCredentialsPrincipalProtoScope.LDAP_USER:
            return ldap_user()
        if self is SecurityCredentialsPrincipalProtoScope.LDAP_GROUP:
            return ldap_group()
        if self is SecurityCredentialsPrincipalProtoScope.MDB_USER:
            return mdb_user()
        if self is SecurityCredentialsPrincipalProtoScope.MDB_GROUP:
            return mdb_group()
        if self is SecurityCredentialsPrincipalProtoScope.POSTINI_USER:
            return postini_user()
        if self is SecurityCredentialsPrincipalProtoScope.CONTACT_GROUP:
            return contact_group()
        if self is SecurityCredentialsPrincipalProtoScope.SIMPLE_SECRET_HOLDER:
            return simple_secret_holder()
        if self is SecurityCredentialsPrincipalProtoScope.SIGNING_KEY_POSSESSOR:
            return signing_key_possessor()
        if self is SecurityCredentialsPrincipalProtoScope.ALL_AUTHENTICATED_USERS:
            return all_authenticated_users()
        if self is SecurityCredentialsPrincipalProtoScope.OAUTH_CONSUMER:
            return oauth_consumer()
        if self is SecurityCredentialsPrincipalProtoScope.HOST:
            return host()
        if self is SecurityCredentialsPrincipalProtoScope.SOCIAL_GRAPH_NODE:
            return social_graph_node()
        if self is SecurityCredentialsPrincipalProtoScope.EMAIL_OWNER:
            return email_owner()
        if self is SecurityCredentialsPrincipalProtoScope.CAP_TOKEN_HOLDER:
            return cap_token_holder()
        if self is SecurityCredentialsPrincipalProtoScope.CIRCLE:
            return circle()
        if self is SecurityCredentialsPrincipalProtoScope.SQUARE:
            return square()
        if self is SecurityCredentialsPrincipalProtoScope.EVENT:
            return event()
        if self is SecurityCredentialsPrincipalProtoScope.RESOURCE_ROLE:
            return resource_role()
        if self is SecurityCredentialsPrincipalProtoScope.CHAT:
            return chat()
        if self is SecurityCredentialsPrincipalProtoScope.YOUTUBE_USER:
            return youtube_user()
        if self is SecurityCredentialsPrincipalProtoScope.UNUSED_ZWIEBACK_SESSION:
            return unused_zwieback_session()
        if self is SecurityCredentialsPrincipalProtoScope.ZWIEBACK_SESSION:
            return zwieback_session()
        if self is SecurityCredentialsPrincipalProtoScope.RBAC_ROLE:
            return rbac_role()
        if self is SecurityCredentialsPrincipalProtoScope.RBAC_SUBJECT:
            return rbac_subject()
        if self is SecurityCredentialsPrincipalProtoScope.CLOUD_PRINCIPAL:
            return cloud_principal()
