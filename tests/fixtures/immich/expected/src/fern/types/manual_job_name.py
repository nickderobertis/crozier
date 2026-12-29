

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ManualJobName(enum.StrEnum):
    """
    Manual job name
    """

    PERSON_CLEANUP = "person-cleanup"
    TAG_CLEANUP = "tag-cleanup"
    USER_CLEANUP = "user-cleanup"
    MEMORY_CLEANUP = "memory-cleanup"
    MEMORY_CREATE = "memory-create"
    BACKUP_DATABASE = "backup-database"
    INTEGRITY_MISSING_FILES = "integrity-missing-files"
    INTEGRITY_UNTRACKED_FILES = "integrity-untracked-files"
    INTEGRITY_CHECKSUM_MISMATCH = "integrity-checksum-mismatch"
    INTEGRITY_MISSING_FILES_REFRESH = "integrity-missing-files-refresh"
    INTEGRITY_UNTRACKED_FILES_REFRESH = "integrity-untracked-files-refresh"
    INTEGRITY_CHECKSUM_MISMATCH_REFRESH = "integrity-checksum-mismatch-refresh"
    INTEGRITY_MISSING_FILES_DELETE_ALL = "integrity-missing-files-delete-all"
    INTEGRITY_UNTRACKED_FILES_DELETE_ALL = "integrity-untracked-files-delete-all"
    INTEGRITY_CHECKSUM_MISMATCH_DELETE_ALL = "integrity-checksum-mismatch-delete-all"

    def visit(
        self,
        person_cleanup: typing.Callable[[], T_Result],
        tag_cleanup: typing.Callable[[], T_Result],
        user_cleanup: typing.Callable[[], T_Result],
        memory_cleanup: typing.Callable[[], T_Result],
        memory_create: typing.Callable[[], T_Result],
        backup_database: typing.Callable[[], T_Result],
        integrity_missing_files: typing.Callable[[], T_Result],
        integrity_untracked_files: typing.Callable[[], T_Result],
        integrity_checksum_mismatch: typing.Callable[[], T_Result],
        integrity_missing_files_refresh: typing.Callable[[], T_Result],
        integrity_untracked_files_refresh: typing.Callable[[], T_Result],
        integrity_checksum_mismatch_refresh: typing.Callable[[], T_Result],
        integrity_missing_files_delete_all: typing.Callable[[], T_Result],
        integrity_untracked_files_delete_all: typing.Callable[[], T_Result],
        integrity_checksum_mismatch_delete_all: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ManualJobName.PERSON_CLEANUP:
            return person_cleanup()
        if self is ManualJobName.TAG_CLEANUP:
            return tag_cleanup()
        if self is ManualJobName.USER_CLEANUP:
            return user_cleanup()
        if self is ManualJobName.MEMORY_CLEANUP:
            return memory_cleanup()
        if self is ManualJobName.MEMORY_CREATE:
            return memory_create()
        if self is ManualJobName.BACKUP_DATABASE:
            return backup_database()
        if self is ManualJobName.INTEGRITY_MISSING_FILES:
            return integrity_missing_files()
        if self is ManualJobName.INTEGRITY_UNTRACKED_FILES:
            return integrity_untracked_files()
        if self is ManualJobName.INTEGRITY_CHECKSUM_MISMATCH:
            return integrity_checksum_mismatch()
        if self is ManualJobName.INTEGRITY_MISSING_FILES_REFRESH:
            return integrity_missing_files_refresh()
        if self is ManualJobName.INTEGRITY_UNTRACKED_FILES_REFRESH:
            return integrity_untracked_files_refresh()
        if self is ManualJobName.INTEGRITY_CHECKSUM_MISMATCH_REFRESH:
            return integrity_checksum_mismatch_refresh()
        if self is ManualJobName.INTEGRITY_MISSING_FILES_DELETE_ALL:
            return integrity_missing_files_delete_all()
        if self is ManualJobName.INTEGRITY_UNTRACKED_FILES_DELETE_ALL:
            return integrity_untracked_files_delete_all()
        if self is ManualJobName.INTEGRITY_CHECKSUM_MISMATCH_DELETE_ALL:
            return integrity_checksum_mismatch_delete_all()
