

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationType(enum.StrEnum):
    """
    Notification type
    """

    JOB_FAILED = "JobFailed"
    BACKUP_FAILED = "BackupFailed"
    SYSTEM_MESSAGE = "SystemMessage"
    ALBUM_INVITE = "AlbumInvite"
    ALBUM_UPDATE = "AlbumUpdate"
    CLUSTER_GROUP_REQUEST = "ClusterGroupRequest"
    CUSTOM = "Custom"

    def visit(
        self,
        job_failed: typing.Callable[[], T_Result],
        backup_failed: typing.Callable[[], T_Result],
        system_message: typing.Callable[[], T_Result],
        album_invite: typing.Callable[[], T_Result],
        album_update: typing.Callable[[], T_Result],
        cluster_group_request: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationType.JOB_FAILED:
            return job_failed()
        if self is NotificationType.BACKUP_FAILED:
            return backup_failed()
        if self is NotificationType.SYSTEM_MESSAGE:
            return system_message()
        if self is NotificationType.ALBUM_INVITE:
            return album_invite()
        if self is NotificationType.ALBUM_UPDATE:
            return album_update()
        if self is NotificationType.CLUSTER_GROUP_REQUEST:
            return cluster_group_request()
        if self is NotificationType.CUSTOM:
            return custom()
