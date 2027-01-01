

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListConfigurationAuditLogsRequestEventItem(enum.StrEnum):
    ADMIN_CONSOLE_LOGIN = "ADMIN_CONSOLE.LOGIN"
    ADMIN_CONSOLE_LOGOUT = "ADMIN_CONSOLE.LOGOUT"
    API_KEY_CREATE = "API_KEY.CREATE"
    API_KEY_EXPIRED = "API_KEY.EXPIRED"
    API_KEY_REVOKE = "API_KEY.REVOKE"
    BILLING_CANCEL_SUBSCRIPTION = "BILLING.CANCEL.SUBSCRIPTION"
    BILLING_CREATE_SUBSCRIPTION = "BILLING.CREATE.SUBSCRIPTION"
    BILLING_UPDATE_ADDRESS = "BILLING.UPDATE.ADDRESS"
    BILLING_UPDATE_BILLING_OWNER = "BILLING.UPDATE.BILLING_OWNER"
    BILLING_UPDATE_EMAIL = "BILLING.UPDATE.EMAIL"
    BILLING_UPDATE_PAYMENT_INFO = "BILLING.UPDATE.PAYMENT_INFO"
    BILLING_UPDATE_STRIPE_CUSTOMER_ID = "BILLING.UPDATE.STRIPE_CUSTOMER_ID"
    BILLING_UPDATE_SUBSCRIPTION = "BILLING.UPDATE.SUBSCRIPTION"
    FAILED_REQUEST_UPDATE = "FAILED_REQUEST.UPDATE"
    GROUP_PUSH_GROUP_ATTRIBUTES = "GROUP.PUSH_GROUP.ATTRIBUTES"
    INVITE_ACCEPT_FEATURE = "INVITE.ACCEPT.FEATURE"
    INVITE_ACCEPT_NODE_SHARE = "INVITE.ACCEPT.NODE_SHARE"
    INVITE_ACCEPT_TAILNET_INVITE = "INVITE.ACCEPT.TAILNET_INVITE"
    INVITE_CREATE_FEATURE = "INVITE.CREATE.FEATURE"
    INVITE_CREATE_NODE_SHARE = "INVITE.CREATE.NODE_SHARE"
    INVITE_CREATE_TAILNET_INVITE = "INVITE.CREATE.TAILNET_INVITE"
    INVITE_DELETE_NODE_SHARE = "INVITE.DELETE.NODE_SHARE"
    INVITE_DELETE_TAILNET_INVITE = "INVITE.DELETE.TAILNET_INVITE"
    INVITE_RESEND_NODE_SHARE = "INVITE.RESEND.NODE_SHARE"
    INVITE_RESEND_TAILNET_INVITE = "INVITE.RESEND.TAILNET_INVITE"
    NODE_APPROVE = "NODE.APPROVE"
    NODE_CREATE = "NODE.CREATE"
    NODE_CREATE_ATTRIBUTES = "NODE.CREATE.ATTRIBUTES"
    NODE_DELETE = "NODE.DELETE"
    NODE_DELETE_ATTRIBUTES = "NODE.DELETE.ATTRIBUTES"
    NODE_DISABLE_KEY_EXPIRY = "NODE.DISABLE.KEY_EXPIRY"
    NODE_DISCONNECT_NODE_CLIENT_LOG = "NODE.DISCONNECT_NODE.CLIENT_LOG"
    NODE_ENABLE_KEY_EXPIRY = "NODE.ENABLE.KEY_EXPIRY"
    NODE_EXPIRED_KEY_EXPIRY_TIME = "NODE.EXPIRED.KEY_EXPIRY_TIME"
    NODE_LOGIN = "NODE.LOGIN"
    NODE_LOGOUT = "NODE.LOGOUT"
    NODE_REVOKE = "NODE.REVOKE"
    NODE_UPDATE_ACL_TAGS = "NODE.UPDATE.ACL_TAGS"
    NODE_UPDATE_ALLOWED_IPS = "NODE.UPDATE.ALLOWED_IPS"
    NODE_UPDATE_ATTRIBUTES = "NODE.UPDATE.ATTRIBUTES"
    NODE_UPDATE_AUTO_APPROVED_ROUTES = "NODE.UPDATE.AUTO_APPROVED_ROUTES"
    NODE_UPDATE_EXIT_NODE = "NODE.UPDATE.EXIT_NODE"
    NODE_UPDATE_KEY_EXPIRY_TIME = "NODE.UPDATE.KEY_EXPIRY_TIME"
    NODE_UPDATE_MACHINE_NAME = "NODE.UPDATE.MACHINE_NAME"
    NODE_UPDATE_POSTURE_IDENTITY = "NODE.UPDATE.POSTURE_IDENTITY"
    NODE_UPDATE_TKA = "NODE.UPDATE.TKA"
    SHARE_CREATE = "SHARE.CREATE"
    SHARE_DELETE = "SHARE.DELETE"
    SHARE_UPDATE = "SHARE.UPDATE"
    TAILNET_ACCEPT_FEATURE = "TAILNET.ACCEPT.FEATURE"
    TAILNET_CREATE = "TAILNET.CREATE"
    TAILNET_CREATE_LOGSTREAM_ENDPOINT = "TAILNET.CREATE.LOGSTREAM_ENDPOINT"
    TAILNET_CREATE_POSTURE_INTEGRATION = "TAILNET.CREATE.POSTURE_INTEGRATION"
    TAILNET_CREATE_TKA = "TAILNET.CREATE.TKA"
    TAILNET_DELETE_LOGSTREAM_ENDPOINT = "TAILNET.DELETE.LOGSTREAM_ENDPOINT"
    TAILNET_DELETE_POSTURE_INTEGRATION = "TAILNET.DELETE.POSTURE_INTEGRATION"
    TAILNET_DELETE_TKA = "TAILNET.DELETE.TKA"
    TAILNET_DISABLE_COLLECT_POSTURE_IDENTITY = "TAILNET.DISABLE.COLLECT_POSTURE_IDENTITY"
    TAILNET_DISABLE_COLLECT_SERVICES = "TAILNET.DISABLE.COLLECT_SERVICES"
    TAILNET_DISABLE_FILE_SHARING = "TAILNET.DISABLE.FILE_SHARING"
    TAILNET_DISABLE_GEOSTEERING = "TAILNET.DISABLE.GEOSTEERING"
    TAILNET_DISABLE_HTTPS = "TAILNET.DISABLE.HTTPS"
    TAILNET_DISABLE_LOG_EXIT_FLOWS = "TAILNET.DISABLE.LOG_EXIT_FLOWS"
    TAILNET_DISABLE_MACHINE_APPROVAL_NEEDED = "TAILNET.DISABLE.MACHINE_APPROVAL_NEEDED"
    TAILNET_DISABLE_MAGIC_DNS = "TAILNET.DISABLE.MAGIC_DNS"
    TAILNET_DISABLE_MULLVAD_VPN = "TAILNET.DISABLE.MULLVAD_VPN"
    TAILNET_DISABLE_NETWORK_FLOW_LOGGING = "TAILNET.DISABLE.NETWORK_FLOW_LOGGING"
    TAILNET_DISABLE_SCIM = "TAILNET.DISABLE.SCIM"
    TAILNET_DISABLE_TKA = "TAILNET.DISABLE.TKA"
    TAILNET_DISABLE_USER_APPROVAL_REQUIRED = "TAILNET.DISABLE.USER_APPROVAL_REQUIRED"
    TAILNET_ENABLE_COLLECT_POSTURE_IDENTITY = "TAILNET.ENABLE.COLLECT_POSTURE_IDENTITY"
    TAILNET_ENABLE_COLLECT_SERVICES = "TAILNET.ENABLE.COLLECT_SERVICES"
    TAILNET_ENABLE_FILE_SHARING = "TAILNET.ENABLE.FILE_SHARING"
    TAILNET_ENABLE_GEOSTEERING = "TAILNET.ENABLE.GEOSTEERING"
    TAILNET_ENABLE_HTTPS = "TAILNET.ENABLE.HTTPS"
    TAILNET_ENABLE_LOG_EXIT_FLOWS = "TAILNET.ENABLE.LOG_EXIT_FLOWS"
    TAILNET_ENABLE_MACHINE_APPROVAL_NEEDED = "TAILNET.ENABLE.MACHINE_APPROVAL_NEEDED"
    TAILNET_ENABLE_MAGIC_DNS = "TAILNET.ENABLE.MAGIC_DNS"
    TAILNET_ENABLE_MULLVAD_VPN = "TAILNET.ENABLE.MULLVAD_VPN"
    TAILNET_ENABLE_NETWORK_FLOW_LOGGING = "TAILNET.ENABLE.NETWORK_FLOW_LOGGING"
    TAILNET_ENABLE_SCIM = "TAILNET.ENABLE.SCIM"
    TAILNET_ENABLE_TKA = "TAILNET.ENABLE.TKA"
    TAILNET_ENABLE_USER_APPROVAL_REQUIRED = "TAILNET.ENABLE.USER_APPROVAL_REQUIRED"
    TAILNET_JOIN = "TAILNET.JOIN"
    TAILNET_JOIN_WAITLIST_FEATURE = "TAILNET.JOIN_WAITLIST.FEATURE"
    TAILNET_LEAVE = "TAILNET.LEAVE"
    TAILNET_UPDATE_ACCOUNT_EMAIL = "TAILNET.UPDATE.ACCOUNT_EMAIL"
    TAILNET_UPDATE_ACL = "TAILNET.UPDATE.ACL"
    TAILNET_UPDATE_DNS_CONFIG = "TAILNET.UPDATE.DNS_CONFIG"
    TAILNET_UPDATE_LOGSTREAM_ENDPOINT = "TAILNET.UPDATE.LOGSTREAM_ENDPOINT"
    TAILNET_UPDATE_MAX_KEY_DURATION = "TAILNET.UPDATE.MAX_KEY_DURATION"
    TAILNET_UPDATE_POSTURE_INTEGRATION = "TAILNET.UPDATE.POSTURE_INTEGRATION"
    TAILNET_UPDATE_SECURITY_EMAIL = "TAILNET.UPDATE.SECURITY_EMAIL"
    TAILNET_UPDATE_SUPPORT_EMAIL = "TAILNET.UPDATE.SUPPORT_EMAIL"
    TAILNET_UPDATE_TCD = "TAILNET.UPDATE.TCD"
    TAILNET_UPDATE_TKA = "TAILNET.UPDATE.TKA"
    TAILNET_VERIFY_ACCOUNT_EMAIL = "TAILNET.VERIFY.ACCOUNT_EMAIL"
    TAILNET_VERIFY_SECURITY_EMAIL = "TAILNET.VERIFY.SECURITY_EMAIL"
    TAILNET_VERIFY_SUPPORT_EMAIL = "TAILNET.VERIFY.SUPPORT_EMAIL"
    USER_APPROVE = "USER.APPROVE"
    USER_CREATE = "USER.CREATE"
    USER_DELETE = "USER.DELETE"
    USER_INVITE = "USER.INVITE"
    USER_PUSH_USER_ATTRIBUTES = "USER.PUSH_USER.ATTRIBUTES"
    USER_RESEND_TAILNET_INVITE = "USER.RESEND.TAILNET_INVITE"
    USER_RESTORE = "USER.RESTORE"
    USER_RESTORE_GLOBAL = "USER.RESTORE_GLOBAL"
    USER_SUSPEND = "USER.SUSPEND"
    USER_SUSPEND_GLOBAL = "USER.SUSPEND_GLOBAL"
    USER_UPDATE_USER_ROLE = "USER.UPDATE.USER_ROLE"
    WEBHOOK_ENDPOINT_CREATE = "WEBHOOK_ENDPOINT.CREATE"
    WEBHOOK_ENDPOINT_DELETE = "WEBHOOK_ENDPOINT.DELETE"
    WEBHOOK_ENDPOINT_UPDATE_SECRET = "WEBHOOK_ENDPOINT.UPDATE.SECRET"
    WEBHOOK_ENDPOINT_UPDATE_SUBSCRIBED_EVENTS = "WEBHOOK_ENDPOINT.UPDATE.SUBSCRIBED_EVENTS"
    WEB_INTERFACE_LOGIN = "WEB_INTERFACE.LOGIN"
    WEB_INTERFACE_LOGOUT = "WEB_INTERFACE.LOGOUT"

    def visit(
        self,
        admin_console_login: typing.Callable[[], T_Result],
        admin_console_logout: typing.Callable[[], T_Result],
        api_key_create: typing.Callable[[], T_Result],
        api_key_expired: typing.Callable[[], T_Result],
        api_key_revoke: typing.Callable[[], T_Result],
        billing_cancel_subscription: typing.Callable[[], T_Result],
        billing_create_subscription: typing.Callable[[], T_Result],
        billing_update_address: typing.Callable[[], T_Result],
        billing_update_billing_owner: typing.Callable[[], T_Result],
        billing_update_email: typing.Callable[[], T_Result],
        billing_update_payment_info: typing.Callable[[], T_Result],
        billing_update_stripe_customer_id: typing.Callable[[], T_Result],
        billing_update_subscription: typing.Callable[[], T_Result],
        failed_request_update: typing.Callable[[], T_Result],
        group_push_group_attributes: typing.Callable[[], T_Result],
        invite_accept_feature: typing.Callable[[], T_Result],
        invite_accept_node_share: typing.Callable[[], T_Result],
        invite_accept_tailnet_invite: typing.Callable[[], T_Result],
        invite_create_feature: typing.Callable[[], T_Result],
        invite_create_node_share: typing.Callable[[], T_Result],
        invite_create_tailnet_invite: typing.Callable[[], T_Result],
        invite_delete_node_share: typing.Callable[[], T_Result],
        invite_delete_tailnet_invite: typing.Callable[[], T_Result],
        invite_resend_node_share: typing.Callable[[], T_Result],
        invite_resend_tailnet_invite: typing.Callable[[], T_Result],
        node_approve: typing.Callable[[], T_Result],
        node_create: typing.Callable[[], T_Result],
        node_create_attributes: typing.Callable[[], T_Result],
        node_delete: typing.Callable[[], T_Result],
        node_delete_attributes: typing.Callable[[], T_Result],
        node_disable_key_expiry: typing.Callable[[], T_Result],
        node_disconnect_node_client_log: typing.Callable[[], T_Result],
        node_enable_key_expiry: typing.Callable[[], T_Result],
        node_expired_key_expiry_time: typing.Callable[[], T_Result],
        node_login: typing.Callable[[], T_Result],
        node_logout: typing.Callable[[], T_Result],
        node_revoke: typing.Callable[[], T_Result],
        node_update_acl_tags: typing.Callable[[], T_Result],
        node_update_allowed_ips: typing.Callable[[], T_Result],
        node_update_attributes: typing.Callable[[], T_Result],
        node_update_auto_approved_routes: typing.Callable[[], T_Result],
        node_update_exit_node: typing.Callable[[], T_Result],
        node_update_key_expiry_time: typing.Callable[[], T_Result],
        node_update_machine_name: typing.Callable[[], T_Result],
        node_update_posture_identity: typing.Callable[[], T_Result],
        node_update_tka: typing.Callable[[], T_Result],
        share_create: typing.Callable[[], T_Result],
        share_delete: typing.Callable[[], T_Result],
        share_update: typing.Callable[[], T_Result],
        tailnet_accept_feature: typing.Callable[[], T_Result],
        tailnet_create: typing.Callable[[], T_Result],
        tailnet_create_logstream_endpoint: typing.Callable[[], T_Result],
        tailnet_create_posture_integration: typing.Callable[[], T_Result],
        tailnet_create_tka: typing.Callable[[], T_Result],
        tailnet_delete_logstream_endpoint: typing.Callable[[], T_Result],
        tailnet_delete_posture_integration: typing.Callable[[], T_Result],
        tailnet_delete_tka: typing.Callable[[], T_Result],
        tailnet_disable_collect_posture_identity: typing.Callable[[], T_Result],
        tailnet_disable_collect_services: typing.Callable[[], T_Result],
        tailnet_disable_file_sharing: typing.Callable[[], T_Result],
        tailnet_disable_geosteering: typing.Callable[[], T_Result],
        tailnet_disable_https: typing.Callable[[], T_Result],
        tailnet_disable_log_exit_flows: typing.Callable[[], T_Result],
        tailnet_disable_machine_approval_needed: typing.Callable[[], T_Result],
        tailnet_disable_magic_dns: typing.Callable[[], T_Result],
        tailnet_disable_mullvad_vpn: typing.Callable[[], T_Result],
        tailnet_disable_network_flow_logging: typing.Callable[[], T_Result],
        tailnet_disable_scim: typing.Callable[[], T_Result],
        tailnet_disable_tka: typing.Callable[[], T_Result],
        tailnet_disable_user_approval_required: typing.Callable[[], T_Result],
        tailnet_enable_collect_posture_identity: typing.Callable[[], T_Result],
        tailnet_enable_collect_services: typing.Callable[[], T_Result],
        tailnet_enable_file_sharing: typing.Callable[[], T_Result],
        tailnet_enable_geosteering: typing.Callable[[], T_Result],
        tailnet_enable_https: typing.Callable[[], T_Result],
        tailnet_enable_log_exit_flows: typing.Callable[[], T_Result],
        tailnet_enable_machine_approval_needed: typing.Callable[[], T_Result],
        tailnet_enable_magic_dns: typing.Callable[[], T_Result],
        tailnet_enable_mullvad_vpn: typing.Callable[[], T_Result],
        tailnet_enable_network_flow_logging: typing.Callable[[], T_Result],
        tailnet_enable_scim: typing.Callable[[], T_Result],
        tailnet_enable_tka: typing.Callable[[], T_Result],
        tailnet_enable_user_approval_required: typing.Callable[[], T_Result],
        tailnet_join: typing.Callable[[], T_Result],
        tailnet_join_waitlist_feature: typing.Callable[[], T_Result],
        tailnet_leave: typing.Callable[[], T_Result],
        tailnet_update_account_email: typing.Callable[[], T_Result],
        tailnet_update_acl: typing.Callable[[], T_Result],
        tailnet_update_dns_config: typing.Callable[[], T_Result],
        tailnet_update_logstream_endpoint: typing.Callable[[], T_Result],
        tailnet_update_max_key_duration: typing.Callable[[], T_Result],
        tailnet_update_posture_integration: typing.Callable[[], T_Result],
        tailnet_update_security_email: typing.Callable[[], T_Result],
        tailnet_update_support_email: typing.Callable[[], T_Result],
        tailnet_update_tcd: typing.Callable[[], T_Result],
        tailnet_update_tka: typing.Callable[[], T_Result],
        tailnet_verify_account_email: typing.Callable[[], T_Result],
        tailnet_verify_security_email: typing.Callable[[], T_Result],
        tailnet_verify_support_email: typing.Callable[[], T_Result],
        user_approve: typing.Callable[[], T_Result],
        user_create: typing.Callable[[], T_Result],
        user_delete: typing.Callable[[], T_Result],
        user_invite: typing.Callable[[], T_Result],
        user_push_user_attributes: typing.Callable[[], T_Result],
        user_resend_tailnet_invite: typing.Callable[[], T_Result],
        user_restore: typing.Callable[[], T_Result],
        user_restore_global: typing.Callable[[], T_Result],
        user_suspend: typing.Callable[[], T_Result],
        user_suspend_global: typing.Callable[[], T_Result],
        user_update_user_role: typing.Callable[[], T_Result],
        webhook_endpoint_create: typing.Callable[[], T_Result],
        webhook_endpoint_delete: typing.Callable[[], T_Result],
        webhook_endpoint_update_secret: typing.Callable[[], T_Result],
        webhook_endpoint_update_subscribed_events: typing.Callable[[], T_Result],
        web_interface_login: typing.Callable[[], T_Result],
        web_interface_logout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListConfigurationAuditLogsRequestEventItem.ADMIN_CONSOLE_LOGIN:
            return admin_console_login()
        if self is ListConfigurationAuditLogsRequestEventItem.ADMIN_CONSOLE_LOGOUT:
            return admin_console_logout()
        if self is ListConfigurationAuditLogsRequestEventItem.API_KEY_CREATE:
            return api_key_create()
        if self is ListConfigurationAuditLogsRequestEventItem.API_KEY_EXPIRED:
            return api_key_expired()
        if self is ListConfigurationAuditLogsRequestEventItem.API_KEY_REVOKE:
            return api_key_revoke()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_CANCEL_SUBSCRIPTION:
            return billing_cancel_subscription()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_CREATE_SUBSCRIPTION:
            return billing_create_subscription()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_UPDATE_ADDRESS:
            return billing_update_address()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_UPDATE_BILLING_OWNER:
            return billing_update_billing_owner()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_UPDATE_EMAIL:
            return billing_update_email()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_UPDATE_PAYMENT_INFO:
            return billing_update_payment_info()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_UPDATE_STRIPE_CUSTOMER_ID:
            return billing_update_stripe_customer_id()
        if self is ListConfigurationAuditLogsRequestEventItem.BILLING_UPDATE_SUBSCRIPTION:
            return billing_update_subscription()
        if self is ListConfigurationAuditLogsRequestEventItem.FAILED_REQUEST_UPDATE:
            return failed_request_update()
        if self is ListConfigurationAuditLogsRequestEventItem.GROUP_PUSH_GROUP_ATTRIBUTES:
            return group_push_group_attributes()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_ACCEPT_FEATURE:
            return invite_accept_feature()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_ACCEPT_NODE_SHARE:
            return invite_accept_node_share()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_ACCEPT_TAILNET_INVITE:
            return invite_accept_tailnet_invite()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_CREATE_FEATURE:
            return invite_create_feature()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_CREATE_NODE_SHARE:
            return invite_create_node_share()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_CREATE_TAILNET_INVITE:
            return invite_create_tailnet_invite()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_DELETE_NODE_SHARE:
            return invite_delete_node_share()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_DELETE_TAILNET_INVITE:
            return invite_delete_tailnet_invite()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_RESEND_NODE_SHARE:
            return invite_resend_node_share()
        if self is ListConfigurationAuditLogsRequestEventItem.INVITE_RESEND_TAILNET_INVITE:
            return invite_resend_tailnet_invite()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_APPROVE:
            return node_approve()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_CREATE:
            return node_create()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_CREATE_ATTRIBUTES:
            return node_create_attributes()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_DELETE:
            return node_delete()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_DELETE_ATTRIBUTES:
            return node_delete_attributes()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_DISABLE_KEY_EXPIRY:
            return node_disable_key_expiry()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_DISCONNECT_NODE_CLIENT_LOG:
            return node_disconnect_node_client_log()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_ENABLE_KEY_EXPIRY:
            return node_enable_key_expiry()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_EXPIRED_KEY_EXPIRY_TIME:
            return node_expired_key_expiry_time()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_LOGIN:
            return node_login()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_LOGOUT:
            return node_logout()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_REVOKE:
            return node_revoke()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_ACL_TAGS:
            return node_update_acl_tags()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_ALLOWED_IPS:
            return node_update_allowed_ips()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_ATTRIBUTES:
            return node_update_attributes()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_AUTO_APPROVED_ROUTES:
            return node_update_auto_approved_routes()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_EXIT_NODE:
            return node_update_exit_node()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_KEY_EXPIRY_TIME:
            return node_update_key_expiry_time()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_MACHINE_NAME:
            return node_update_machine_name()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_POSTURE_IDENTITY:
            return node_update_posture_identity()
        if self is ListConfigurationAuditLogsRequestEventItem.NODE_UPDATE_TKA:
            return node_update_tka()
        if self is ListConfigurationAuditLogsRequestEventItem.SHARE_CREATE:
            return share_create()
        if self is ListConfigurationAuditLogsRequestEventItem.SHARE_DELETE:
            return share_delete()
        if self is ListConfigurationAuditLogsRequestEventItem.SHARE_UPDATE:
            return share_update()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ACCEPT_FEATURE:
            return tailnet_accept_feature()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_CREATE:
            return tailnet_create()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_CREATE_LOGSTREAM_ENDPOINT:
            return tailnet_create_logstream_endpoint()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_CREATE_POSTURE_INTEGRATION:
            return tailnet_create_posture_integration()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_CREATE_TKA:
            return tailnet_create_tka()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DELETE_LOGSTREAM_ENDPOINT:
            return tailnet_delete_logstream_endpoint()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DELETE_POSTURE_INTEGRATION:
            return tailnet_delete_posture_integration()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DELETE_TKA:
            return tailnet_delete_tka()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_COLLECT_POSTURE_IDENTITY:
            return tailnet_disable_collect_posture_identity()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_COLLECT_SERVICES:
            return tailnet_disable_collect_services()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_FILE_SHARING:
            return tailnet_disable_file_sharing()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_GEOSTEERING:
            return tailnet_disable_geosteering()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_HTTPS:
            return tailnet_disable_https()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_LOG_EXIT_FLOWS:
            return tailnet_disable_log_exit_flows()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_MACHINE_APPROVAL_NEEDED:
            return tailnet_disable_machine_approval_needed()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_MAGIC_DNS:
            return tailnet_disable_magic_dns()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_MULLVAD_VPN:
            return tailnet_disable_mullvad_vpn()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_NETWORK_FLOW_LOGGING:
            return tailnet_disable_network_flow_logging()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_SCIM:
            return tailnet_disable_scim()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_TKA:
            return tailnet_disable_tka()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_DISABLE_USER_APPROVAL_REQUIRED:
            return tailnet_disable_user_approval_required()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_COLLECT_POSTURE_IDENTITY:
            return tailnet_enable_collect_posture_identity()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_COLLECT_SERVICES:
            return tailnet_enable_collect_services()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_FILE_SHARING:
            return tailnet_enable_file_sharing()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_GEOSTEERING:
            return tailnet_enable_geosteering()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_HTTPS:
            return tailnet_enable_https()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_LOG_EXIT_FLOWS:
            return tailnet_enable_log_exit_flows()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_MACHINE_APPROVAL_NEEDED:
            return tailnet_enable_machine_approval_needed()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_MAGIC_DNS:
            return tailnet_enable_magic_dns()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_MULLVAD_VPN:
            return tailnet_enable_mullvad_vpn()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_NETWORK_FLOW_LOGGING:
            return tailnet_enable_network_flow_logging()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_SCIM:
            return tailnet_enable_scim()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_TKA:
            return tailnet_enable_tka()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_ENABLE_USER_APPROVAL_REQUIRED:
            return tailnet_enable_user_approval_required()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_JOIN:
            return tailnet_join()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_JOIN_WAITLIST_FEATURE:
            return tailnet_join_waitlist_feature()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_LEAVE:
            return tailnet_leave()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_ACCOUNT_EMAIL:
            return tailnet_update_account_email()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_ACL:
            return tailnet_update_acl()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_DNS_CONFIG:
            return tailnet_update_dns_config()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_LOGSTREAM_ENDPOINT:
            return tailnet_update_logstream_endpoint()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_MAX_KEY_DURATION:
            return tailnet_update_max_key_duration()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_POSTURE_INTEGRATION:
            return tailnet_update_posture_integration()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_SECURITY_EMAIL:
            return tailnet_update_security_email()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_SUPPORT_EMAIL:
            return tailnet_update_support_email()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_TCD:
            return tailnet_update_tcd()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_UPDATE_TKA:
            return tailnet_update_tka()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_VERIFY_ACCOUNT_EMAIL:
            return tailnet_verify_account_email()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_VERIFY_SECURITY_EMAIL:
            return tailnet_verify_security_email()
        if self is ListConfigurationAuditLogsRequestEventItem.TAILNET_VERIFY_SUPPORT_EMAIL:
            return tailnet_verify_support_email()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_APPROVE:
            return user_approve()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_CREATE:
            return user_create()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_DELETE:
            return user_delete()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_INVITE:
            return user_invite()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_PUSH_USER_ATTRIBUTES:
            return user_push_user_attributes()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_RESEND_TAILNET_INVITE:
            return user_resend_tailnet_invite()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_RESTORE:
            return user_restore()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_RESTORE_GLOBAL:
            return user_restore_global()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_SUSPEND:
            return user_suspend()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_SUSPEND_GLOBAL:
            return user_suspend_global()
        if self is ListConfigurationAuditLogsRequestEventItem.USER_UPDATE_USER_ROLE:
            return user_update_user_role()
        if self is ListConfigurationAuditLogsRequestEventItem.WEBHOOK_ENDPOINT_CREATE:
            return webhook_endpoint_create()
        if self is ListConfigurationAuditLogsRequestEventItem.WEBHOOK_ENDPOINT_DELETE:
            return webhook_endpoint_delete()
        if self is ListConfigurationAuditLogsRequestEventItem.WEBHOOK_ENDPOINT_UPDATE_SECRET:
            return webhook_endpoint_update_secret()
        if self is ListConfigurationAuditLogsRequestEventItem.WEBHOOK_ENDPOINT_UPDATE_SUBSCRIBED_EVENTS:
            return webhook_endpoint_update_subscribed_events()
        if self is ListConfigurationAuditLogsRequestEventItem.WEB_INTERFACE_LOGIN:
            return web_interface_login()
        if self is ListConfigurationAuditLogsRequestEventItem.WEB_INTERFACE_LOGOUT:
            return web_interface_logout()
