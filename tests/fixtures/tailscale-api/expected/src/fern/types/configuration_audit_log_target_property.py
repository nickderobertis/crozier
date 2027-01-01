

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationAuditLogTargetProperty(enum.StrEnum):
    """
    The property name on this target which was updated by the event. When empty, the event didn't update any fields on this target.
    """

    ACL = "ACL"
    ACL_TAGS = "ACL_TAGS"
    ACCOUNT_EMAIL = "ACCOUNT_EMAIL"
    ADDRESS = "ADDRESS"
    ALLOWED_IPS = "ALLOWED_IPS"
    AUTO_APPROVED_ROUTES = "AUTO_APPROVED_ROUTES"
    ATTRIBUTES = "ATTRIBUTES"
    BILLING_OWNER = "BILLING_OWNER"
    COLLECT_SERVICES = "COLLECT_SERVICES"
    COLLECT_POSTURE_IDENTITY = "COLLECT_POSTURE_IDENTITY"
    MULLVAD_VPN = "MULLVAD_VPN"
    DNS_CONFIG = "DNS_CONFIG"
    EMAIL = "EMAIL"
    EXIT_NODE = "EXIT_NODE"
    FEATURE = "FEATURE"
    FILE_SHARING = "FILE_SHARING"
    HTTPS = "HTTPS"
    KEY_EXPIRY_TIME = "KEY_EXPIRY_TIME"
    KEY_EXPIRY = "KEY_EXPIRY"
    LOG_EXIT_FLOWS = "LOG_EXIT_FLOWS"
    LOGSTREAM_ENDPOINT = "LOGSTREAM_ENDPOINT"
    MAGIC_DNS = "MAGIC_DNS"
    MACHINE_AUTH_NEEDED = "MACHINE_AUTH_NEEDED"
    MACHINE_APPROVAL_NEEDED = "MACHINE_APPROVAL_NEEDED"
    USER_APPROVAL_REQUIRED = "USER_APPROVAL_REQUIRED"
    MACHINE_NAME = "MACHINE_NAME"
    MAX_KEY_DURATION = "MAX_KEY_DURATION"
    NETWORK_FLOW_LOGGING = "NETWORK_FLOW_LOGGING"
    GEOSTEERING = "GEOSTEERING"
    NODE_SHARE = "NODE_SHARE"
    TAILNET_INVITE = "TAILNET_INVITE"
    PAYMENT_INFO = "PAYMENT_INFO"
    POSTURE_IDENTITY = "POSTURE_IDENTITY"
    POSTURE_INTEGRATION = "POSTURE_INTEGRATION"
    USER_ROLE = "USER_ROLE"
    SCIM = "SCIM"
    SECURITY_EMAIL = "SECURITY_EMAIL"
    STRIPE_CUSTOMER_ID = "STRIPE_CUSTOMER_ID"
    SUBSCRIPTION = "SUBSCRIPTION"
    SUBSCRIBED_EVENTS = "SUBSCRIBED_EVENTS"
    SUPPORT_EMAIL = "SUPPORT_EMAIL"
    SECRET = "SECRET"
    TCD = "TCD"
    TKA = "TKA"
    AUTH_PROVIDER = "AUTH_PROVIDER"

    def visit(
        self,
        acl: typing.Callable[[], T_Result],
        acl_tags: typing.Callable[[], T_Result],
        account_email: typing.Callable[[], T_Result],
        address: typing.Callable[[], T_Result],
        allowed_ips: typing.Callable[[], T_Result],
        auto_approved_routes: typing.Callable[[], T_Result],
        attributes: typing.Callable[[], T_Result],
        billing_owner: typing.Callable[[], T_Result],
        collect_services: typing.Callable[[], T_Result],
        collect_posture_identity: typing.Callable[[], T_Result],
        mullvad_vpn: typing.Callable[[], T_Result],
        dns_config: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        exit_node: typing.Callable[[], T_Result],
        feature: typing.Callable[[], T_Result],
        file_sharing: typing.Callable[[], T_Result],
        https: typing.Callable[[], T_Result],
        key_expiry_time: typing.Callable[[], T_Result],
        key_expiry: typing.Callable[[], T_Result],
        log_exit_flows: typing.Callable[[], T_Result],
        logstream_endpoint: typing.Callable[[], T_Result],
        magic_dns: typing.Callable[[], T_Result],
        machine_auth_needed: typing.Callable[[], T_Result],
        machine_approval_needed: typing.Callable[[], T_Result],
        user_approval_required: typing.Callable[[], T_Result],
        machine_name: typing.Callable[[], T_Result],
        max_key_duration: typing.Callable[[], T_Result],
        network_flow_logging: typing.Callable[[], T_Result],
        geosteering: typing.Callable[[], T_Result],
        node_share: typing.Callable[[], T_Result],
        tailnet_invite: typing.Callable[[], T_Result],
        payment_info: typing.Callable[[], T_Result],
        posture_identity: typing.Callable[[], T_Result],
        posture_integration: typing.Callable[[], T_Result],
        user_role: typing.Callable[[], T_Result],
        scim: typing.Callable[[], T_Result],
        security_email: typing.Callable[[], T_Result],
        stripe_customer_id: typing.Callable[[], T_Result],
        subscription: typing.Callable[[], T_Result],
        subscribed_events: typing.Callable[[], T_Result],
        support_email: typing.Callable[[], T_Result],
        secret: typing.Callable[[], T_Result],
        tcd: typing.Callable[[], T_Result],
        tka: typing.Callable[[], T_Result],
        auth_provider: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigurationAuditLogTargetProperty.ACL:
            return acl()
        if self is ConfigurationAuditLogTargetProperty.ACL_TAGS:
            return acl_tags()
        if self is ConfigurationAuditLogTargetProperty.ACCOUNT_EMAIL:
            return account_email()
        if self is ConfigurationAuditLogTargetProperty.ADDRESS:
            return address()
        if self is ConfigurationAuditLogTargetProperty.ALLOWED_IPS:
            return allowed_ips()
        if self is ConfigurationAuditLogTargetProperty.AUTO_APPROVED_ROUTES:
            return auto_approved_routes()
        if self is ConfigurationAuditLogTargetProperty.ATTRIBUTES:
            return attributes()
        if self is ConfigurationAuditLogTargetProperty.BILLING_OWNER:
            return billing_owner()
        if self is ConfigurationAuditLogTargetProperty.COLLECT_SERVICES:
            return collect_services()
        if self is ConfigurationAuditLogTargetProperty.COLLECT_POSTURE_IDENTITY:
            return collect_posture_identity()
        if self is ConfigurationAuditLogTargetProperty.MULLVAD_VPN:
            return mullvad_vpn()
        if self is ConfigurationAuditLogTargetProperty.DNS_CONFIG:
            return dns_config()
        if self is ConfigurationAuditLogTargetProperty.EMAIL:
            return email()
        if self is ConfigurationAuditLogTargetProperty.EXIT_NODE:
            return exit_node()
        if self is ConfigurationAuditLogTargetProperty.FEATURE:
            return feature()
        if self is ConfigurationAuditLogTargetProperty.FILE_SHARING:
            return file_sharing()
        if self is ConfigurationAuditLogTargetProperty.HTTPS:
            return https()
        if self is ConfigurationAuditLogTargetProperty.KEY_EXPIRY_TIME:
            return key_expiry_time()
        if self is ConfigurationAuditLogTargetProperty.KEY_EXPIRY:
            return key_expiry()
        if self is ConfigurationAuditLogTargetProperty.LOG_EXIT_FLOWS:
            return log_exit_flows()
        if self is ConfigurationAuditLogTargetProperty.LOGSTREAM_ENDPOINT:
            return logstream_endpoint()
        if self is ConfigurationAuditLogTargetProperty.MAGIC_DNS:
            return magic_dns()
        if self is ConfigurationAuditLogTargetProperty.MACHINE_AUTH_NEEDED:
            return machine_auth_needed()
        if self is ConfigurationAuditLogTargetProperty.MACHINE_APPROVAL_NEEDED:
            return machine_approval_needed()
        if self is ConfigurationAuditLogTargetProperty.USER_APPROVAL_REQUIRED:
            return user_approval_required()
        if self is ConfigurationAuditLogTargetProperty.MACHINE_NAME:
            return machine_name()
        if self is ConfigurationAuditLogTargetProperty.MAX_KEY_DURATION:
            return max_key_duration()
        if self is ConfigurationAuditLogTargetProperty.NETWORK_FLOW_LOGGING:
            return network_flow_logging()
        if self is ConfigurationAuditLogTargetProperty.GEOSTEERING:
            return geosteering()
        if self is ConfigurationAuditLogTargetProperty.NODE_SHARE:
            return node_share()
        if self is ConfigurationAuditLogTargetProperty.TAILNET_INVITE:
            return tailnet_invite()
        if self is ConfigurationAuditLogTargetProperty.PAYMENT_INFO:
            return payment_info()
        if self is ConfigurationAuditLogTargetProperty.POSTURE_IDENTITY:
            return posture_identity()
        if self is ConfigurationAuditLogTargetProperty.POSTURE_INTEGRATION:
            return posture_integration()
        if self is ConfigurationAuditLogTargetProperty.USER_ROLE:
            return user_role()
        if self is ConfigurationAuditLogTargetProperty.SCIM:
            return scim()
        if self is ConfigurationAuditLogTargetProperty.SECURITY_EMAIL:
            return security_email()
        if self is ConfigurationAuditLogTargetProperty.STRIPE_CUSTOMER_ID:
            return stripe_customer_id()
        if self is ConfigurationAuditLogTargetProperty.SUBSCRIPTION:
            return subscription()
        if self is ConfigurationAuditLogTargetProperty.SUBSCRIBED_EVENTS:
            return subscribed_events()
        if self is ConfigurationAuditLogTargetProperty.SUPPORT_EMAIL:
            return support_email()
        if self is ConfigurationAuditLogTargetProperty.SECRET:
            return secret()
        if self is ConfigurationAuditLogTargetProperty.TCD:
            return tcd()
        if self is ConfigurationAuditLogTargetProperty.TKA:
            return tka()
        if self is ConfigurationAuditLogTargetProperty.AUTH_PROVIDER:
            return auth_provider()
