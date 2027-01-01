

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookSubscriptionsItem(enum.StrEnum):
    NODE_CREATED = "nodeCreated"
    NODE_NEEDS_APPROVAL = "nodeNeedsApproval"
    NODE_APPROVED = "nodeApproved"
    NODE_KEY_EXPIRING_IN_ONE_DAY = "nodeKeyExpiringInOneDay"
    NODE_KEY_EXPIRED = "nodeKeyExpired"
    NODE_DELETED = "nodeDeleted"
    NODE_SIGNED = "nodeSigned"
    NODE_NEEDS_SIGNATURE = "nodeNeedsSignature"
    POLICY_UPDATE = "policyUpdate"
    USER_CREATED = "userCreated"
    USER_NEEDS_APPROVAL = "userNeedsApproval"
    USER_SUSPENDED = "userSuspended"
    USER_RESTORED = "userRestored"
    USER_DELETED = "userDeleted"
    USER_APPROVED = "userApproved"
    USER_ROLE_UPDATED = "userRoleUpdated"
    SUBNET_IP_FORWARDING_NOT_ENABLED = "subnetIPForwardingNotEnabled"
    EXIT_NODE_IP_FORWARDING_NOT_ENABLED = "exitNodeIPForwardingNotEnabled"

    def visit(
        self,
        node_created: typing.Callable[[], T_Result],
        node_needs_approval: typing.Callable[[], T_Result],
        node_approved: typing.Callable[[], T_Result],
        node_key_expiring_in_one_day: typing.Callable[[], T_Result],
        node_key_expired: typing.Callable[[], T_Result],
        node_deleted: typing.Callable[[], T_Result],
        node_signed: typing.Callable[[], T_Result],
        node_needs_signature: typing.Callable[[], T_Result],
        policy_update: typing.Callable[[], T_Result],
        user_created: typing.Callable[[], T_Result],
        user_needs_approval: typing.Callable[[], T_Result],
        user_suspended: typing.Callable[[], T_Result],
        user_restored: typing.Callable[[], T_Result],
        user_deleted: typing.Callable[[], T_Result],
        user_approved: typing.Callable[[], T_Result],
        user_role_updated: typing.Callable[[], T_Result],
        subnet_ip_forwarding_not_enabled: typing.Callable[[], T_Result],
        exit_node_ip_forwarding_not_enabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebhookSubscriptionsItem.NODE_CREATED:
            return node_created()
        if self is WebhookSubscriptionsItem.NODE_NEEDS_APPROVAL:
            return node_needs_approval()
        if self is WebhookSubscriptionsItem.NODE_APPROVED:
            return node_approved()
        if self is WebhookSubscriptionsItem.NODE_KEY_EXPIRING_IN_ONE_DAY:
            return node_key_expiring_in_one_day()
        if self is WebhookSubscriptionsItem.NODE_KEY_EXPIRED:
            return node_key_expired()
        if self is WebhookSubscriptionsItem.NODE_DELETED:
            return node_deleted()
        if self is WebhookSubscriptionsItem.NODE_SIGNED:
            return node_signed()
        if self is WebhookSubscriptionsItem.NODE_NEEDS_SIGNATURE:
            return node_needs_signature()
        if self is WebhookSubscriptionsItem.POLICY_UPDATE:
            return policy_update()
        if self is WebhookSubscriptionsItem.USER_CREATED:
            return user_created()
        if self is WebhookSubscriptionsItem.USER_NEEDS_APPROVAL:
            return user_needs_approval()
        if self is WebhookSubscriptionsItem.USER_SUSPENDED:
            return user_suspended()
        if self is WebhookSubscriptionsItem.USER_RESTORED:
            return user_restored()
        if self is WebhookSubscriptionsItem.USER_DELETED:
            return user_deleted()
        if self is WebhookSubscriptionsItem.USER_APPROVED:
            return user_approved()
        if self is WebhookSubscriptionsItem.USER_ROLE_UPDATED:
            return user_role_updated()
        if self is WebhookSubscriptionsItem.SUBNET_IP_FORWARDING_NOT_ENABLED:
            return subnet_ip_forwarding_not_enabled()
        if self is WebhookSubscriptionsItem.EXIT_NODE_IP_FORWARDING_NOT_ENABLED:
            return exit_node_ip_forwarding_not_enabled()
