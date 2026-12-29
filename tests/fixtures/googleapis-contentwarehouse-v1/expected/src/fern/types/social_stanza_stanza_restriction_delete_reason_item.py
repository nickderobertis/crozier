

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialStanzaStanzaRestrictionDeleteReasonItem(enum.StrEnum):
    UNKNOWN_DELETE_REASON = "UNKNOWN_DELETE_REASON"
    USER_ACCOUNT_DELETE = "USER_ACCOUNT_DELETE"
    OWNER_DELETE = "OWNER_DELETE"
    SPAM_ADMIN_DELETE = "SPAM_ADMIN_DELETE"
    SPAM_ADMIN_DELETE_CHILD_PORN = "SPAM_ADMIN_DELETE_CHILD_PORN"
    SYSTEM_DELETE = "SYSTEM_DELETE"
    USER_ACCOUNT_DISABLE = "USER_ACCOUNT_DISABLE"
    DESTINATION_STREAM_OWNER_DELETE = "DESTINATION_STREAM_OWNER_DELETE"
    SBE_ADMIN_TAKEDOWN = "SBE_ADMIN_TAKEDOWN"
    CLIENT_ADMIN_TAKEDOWN = "CLIENT_ADMIN_TAKEDOWN"
    SPAM_ADMIN_SUSPEND = "SPAM_ADMIN_SUSPEND"
    ANCESTOR_DELETE = "ANCESTOR_DELETE"
    USER_PRODUCT_DOWNGRADE = "USER_PRODUCT_DOWNGRADE"
    USER_PRODUCT_SUSPENDED = "USER_PRODUCT_SUSPENDED"
    ENTITY_STATE_CHANGE = "ENTITY_STATE_CHANGE"
    ENTITY_ADMIN_DELETED = "ENTITY_ADMIN_DELETED"
    ENTITY_DELETED_DUE_TO_CLASSIFICATION = "ENTITY_DELETED_DUE_TO_CLASSIFICATION"
    ENTITY_PURGED = "ENTITY_PURGED"
    USER_UNDERAGE = "USER_UNDERAGE"
    YOUTUBE_CHANNEL_HIDDEN = "YOUTUBE_CHANNEL_HIDDEN"
    YOUTUBE_SERVICE_REMOVED = "YOUTUBE_SERVICE_REMOVED"
    YOUTUBE_LIGHTWEIGHT_DELETED = "YOUTUBE_LIGHTWEIGHT_DELETED"
    YOUTUBE_LIGHTWEIGHT_HIDDEN = "YOUTUBE_LIGHTWEIGHT_HIDDEN"

    def visit(
        self,
        unknown_delete_reason: typing.Callable[[], T_Result],
        user_account_delete: typing.Callable[[], T_Result],
        owner_delete: typing.Callable[[], T_Result],
        spam_admin_delete: typing.Callable[[], T_Result],
        spam_admin_delete_child_porn: typing.Callable[[], T_Result],
        system_delete: typing.Callable[[], T_Result],
        user_account_disable: typing.Callable[[], T_Result],
        destination_stream_owner_delete: typing.Callable[[], T_Result],
        sbe_admin_takedown: typing.Callable[[], T_Result],
        client_admin_takedown: typing.Callable[[], T_Result],
        spam_admin_suspend: typing.Callable[[], T_Result],
        ancestor_delete: typing.Callable[[], T_Result],
        user_product_downgrade: typing.Callable[[], T_Result],
        user_product_suspended: typing.Callable[[], T_Result],
        entity_state_change: typing.Callable[[], T_Result],
        entity_admin_deleted: typing.Callable[[], T_Result],
        entity_deleted_due_to_classification: typing.Callable[[], T_Result],
        entity_purged: typing.Callable[[], T_Result],
        user_underage: typing.Callable[[], T_Result],
        youtube_channel_hidden: typing.Callable[[], T_Result],
        youtube_service_removed: typing.Callable[[], T_Result],
        youtube_lightweight_deleted: typing.Callable[[], T_Result],
        youtube_lightweight_hidden: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.UNKNOWN_DELETE_REASON:
            return unknown_delete_reason()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.USER_ACCOUNT_DELETE:
            return user_account_delete()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.OWNER_DELETE:
            return owner_delete()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.SPAM_ADMIN_DELETE:
            return spam_admin_delete()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.SPAM_ADMIN_DELETE_CHILD_PORN:
            return spam_admin_delete_child_porn()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.SYSTEM_DELETE:
            return system_delete()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.USER_ACCOUNT_DISABLE:
            return user_account_disable()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.DESTINATION_STREAM_OWNER_DELETE:
            return destination_stream_owner_delete()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.SBE_ADMIN_TAKEDOWN:
            return sbe_admin_takedown()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.CLIENT_ADMIN_TAKEDOWN:
            return client_admin_takedown()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.SPAM_ADMIN_SUSPEND:
            return spam_admin_suspend()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.ANCESTOR_DELETE:
            return ancestor_delete()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.USER_PRODUCT_DOWNGRADE:
            return user_product_downgrade()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.USER_PRODUCT_SUSPENDED:
            return user_product_suspended()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.ENTITY_STATE_CHANGE:
            return entity_state_change()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.ENTITY_ADMIN_DELETED:
            return entity_admin_deleted()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.ENTITY_DELETED_DUE_TO_CLASSIFICATION:
            return entity_deleted_due_to_classification()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.ENTITY_PURGED:
            return entity_purged()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.USER_UNDERAGE:
            return user_underage()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.YOUTUBE_CHANNEL_HIDDEN:
            return youtube_channel_hidden()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.YOUTUBE_SERVICE_REMOVED:
            return youtube_service_removed()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.YOUTUBE_LIGHTWEIGHT_DELETED:
            return youtube_lightweight_deleted()
        if self is SocialStanzaStanzaRestrictionDeleteReasonItem.YOUTUBE_LIGHTWEIGHT_HIDDEN:
            return youtube_lightweight_hidden()
