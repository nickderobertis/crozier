

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobName(enum.StrEnum):
    """
    Job name
    """

    ASSET_DELETE = "AssetDelete"
    ASSET_DELETE_CHECK = "AssetDeleteCheck"
    ASSET_DETECT_FACES_QUEUE_ALL = "AssetDetectFacesQueueAll"
    ASSET_DETECT_FACES = "AssetDetectFaces"
    ASSET_DETECT_DUPLICATES_QUEUE_ALL = "AssetDetectDuplicatesQueueAll"
    ASSET_DETECT_DUPLICATES = "AssetDetectDuplicates"
    ASSET_EDIT_THUMBNAIL_GENERATION = "AssetEditThumbnailGeneration"
    ASSET_ENCODE_VIDEO_QUEUE_ALL = "AssetEncodeVideoQueueAll"
    ASSET_ENCODE_VIDEO = "AssetEncodeVideo"
    ASSET_EMPTY_TRASH = "AssetEmptyTrash"
    ASSET_EXTRACT_METADATA_QUEUE_ALL = "AssetExtractMetadataQueueAll"
    ASSET_EXTRACT_METADATA = "AssetExtractMetadata"
    ASSET_FILE_MIGRATION = "AssetFileMigration"
    ASSET_GENERATE_THUMBNAILS_QUEUE_ALL = "AssetGenerateThumbnailsQueueAll"
    ASSET_GENERATE_THUMBNAILS = "AssetGenerateThumbnails"
    AUDIT_TABLE_CLEANUP = "AuditTableCleanup"
    DATABASE_BACKUP = "DatabaseBackup"
    FACIAL_RECOGNITION_QUEUE_ALL = "FacialRecognitionQueueAll"
    FACIAL_RECOGNITION = "FacialRecognition"
    FILE_DELETE = "FileDelete"
    FILE_MIGRATION_QUEUE_ALL = "FileMigrationQueueAll"
    LIBRARY_DELETE_CHECK = "LibraryDeleteCheck"
    LIBRARY_DELETE = "LibraryDelete"
    LIBRARY_REMOVE_ASSET = "LibraryRemoveAsset"
    LIBRARY_SCAN_ASSETS_QUEUE_ALL = "LibraryScanAssetsQueueAll"
    LIBRARY_SYNC_ASSETS = "LibrarySyncAssets"
    LIBRARY_SYNC_FILES_QUEUE_ALL = "LibrarySyncFilesQueueAll"
    LIBRARY_SYNC_FILES = "LibrarySyncFiles"
    LIBRARY_SCAN_QUEUE_ALL = "LibraryScanQueueAll"
    HLS_SESSION_CLEANUP = "HlsSessionCleanup"
    MEMORY_CLEANUP = "MemoryCleanup"
    MEMORY_GENERATE = "MemoryGenerate"
    NOTIFICATIONS_CLEANUP = "NotificationsCleanup"
    NOTIFY_USER_SIGNUP = "NotifyUserSignup"
    NOTIFY_ALBUM_INVITE = "NotifyAlbumInvite"
    NOTIFY_ALBUM_UPDATE = "NotifyAlbumUpdate"
    USER_DELETE = "UserDelete"
    USER_DELETE_CHECK = "UserDeleteCheck"
    USER_SYNC_USAGE = "UserSyncUsage"
    PERSON_CLEANUP = "PersonCleanup"
    PERSON_FILE_MIGRATION = "PersonFileMigration"
    PERSON_GENERATE_THUMBNAIL = "PersonGenerateThumbnail"
    SESSION_CLEANUP = "SessionCleanup"
    SEND_MAIL = "SendMail"
    SIDECAR_QUEUE_ALL = "SidecarQueueAll"
    SIDECAR_CHECK = "SidecarCheck"
    SIDECAR_WRITE = "SidecarWrite"
    SMART_SEARCH_QUEUE_ALL = "SmartSearchQueueAll"
    SMART_SEARCH = "SmartSearch"
    STORAGE_TEMPLATE_MIGRATION = "StorageTemplateMigration"
    STORAGE_TEMPLATE_MIGRATION_SINGLE = "StorageTemplateMigrationSingle"
    TAG_CLEANUP = "TagCleanup"
    VERSION_CHECK = "VersionCheck"
    OCR_QUEUE_ALL = "OcrQueueAll"
    OCR = "Ocr"
    WORKFLOW_ASSET_TRIGGER = "WorkflowAssetTrigger"
    INTEGRITY_UNTRACKED_FILES_QUEUE_ALL = "IntegrityUntrackedFilesQueueAll"
    INTEGRITY_UNTRACKED_FILES = "IntegrityUntrackedFiles"
    INTEGRITY_UNTRACKED_REFRESH = "IntegrityUntrackedRefresh"
    INTEGRITY_MISSING_FILES_QUEUE_ALL = "IntegrityMissingFilesQueueAll"
    INTEGRITY_MISSING_FILES = "IntegrityMissingFiles"
    INTEGRITY_MISSING_FILES_REFRESH = "IntegrityMissingFilesRefresh"
    INTEGRITY_CHECKSUM_FILES = "IntegrityChecksumFiles"
    INTEGRITY_CHECKSUM_FILES_REFRESH = "IntegrityChecksumFilesRefresh"
    INTEGRITY_DELETE_REPORT_TYPE = "IntegrityDeleteReportType"
    INTEGRITY_DELETE_REPORTS = "IntegrityDeleteReports"

    def visit(
        self,
        asset_delete: typing.Callable[[], T_Result],
        asset_delete_check: typing.Callable[[], T_Result],
        asset_detect_faces_queue_all: typing.Callable[[], T_Result],
        asset_detect_faces: typing.Callable[[], T_Result],
        asset_detect_duplicates_queue_all: typing.Callable[[], T_Result],
        asset_detect_duplicates: typing.Callable[[], T_Result],
        asset_edit_thumbnail_generation: typing.Callable[[], T_Result],
        asset_encode_video_queue_all: typing.Callable[[], T_Result],
        asset_encode_video: typing.Callable[[], T_Result],
        asset_empty_trash: typing.Callable[[], T_Result],
        asset_extract_metadata_queue_all: typing.Callable[[], T_Result],
        asset_extract_metadata: typing.Callable[[], T_Result],
        asset_file_migration: typing.Callable[[], T_Result],
        asset_generate_thumbnails_queue_all: typing.Callable[[], T_Result],
        asset_generate_thumbnails: typing.Callable[[], T_Result],
        audit_table_cleanup: typing.Callable[[], T_Result],
        database_backup: typing.Callable[[], T_Result],
        facial_recognition_queue_all: typing.Callable[[], T_Result],
        facial_recognition: typing.Callable[[], T_Result],
        file_delete: typing.Callable[[], T_Result],
        file_migration_queue_all: typing.Callable[[], T_Result],
        library_delete_check: typing.Callable[[], T_Result],
        library_delete: typing.Callable[[], T_Result],
        library_remove_asset: typing.Callable[[], T_Result],
        library_scan_assets_queue_all: typing.Callable[[], T_Result],
        library_sync_assets: typing.Callable[[], T_Result],
        library_sync_files_queue_all: typing.Callable[[], T_Result],
        library_sync_files: typing.Callable[[], T_Result],
        library_scan_queue_all: typing.Callable[[], T_Result],
        hls_session_cleanup: typing.Callable[[], T_Result],
        memory_cleanup: typing.Callable[[], T_Result],
        memory_generate: typing.Callable[[], T_Result],
        notifications_cleanup: typing.Callable[[], T_Result],
        notify_user_signup: typing.Callable[[], T_Result],
        notify_album_invite: typing.Callable[[], T_Result],
        notify_album_update: typing.Callable[[], T_Result],
        user_delete: typing.Callable[[], T_Result],
        user_delete_check: typing.Callable[[], T_Result],
        user_sync_usage: typing.Callable[[], T_Result],
        person_cleanup: typing.Callable[[], T_Result],
        person_file_migration: typing.Callable[[], T_Result],
        person_generate_thumbnail: typing.Callable[[], T_Result],
        session_cleanup: typing.Callable[[], T_Result],
        send_mail: typing.Callable[[], T_Result],
        sidecar_queue_all: typing.Callable[[], T_Result],
        sidecar_check: typing.Callable[[], T_Result],
        sidecar_write: typing.Callable[[], T_Result],
        smart_search_queue_all: typing.Callable[[], T_Result],
        smart_search: typing.Callable[[], T_Result],
        storage_template_migration: typing.Callable[[], T_Result],
        storage_template_migration_single: typing.Callable[[], T_Result],
        tag_cleanup: typing.Callable[[], T_Result],
        version_check: typing.Callable[[], T_Result],
        ocr_queue_all: typing.Callable[[], T_Result],
        ocr: typing.Callable[[], T_Result],
        workflow_asset_trigger: typing.Callable[[], T_Result],
        integrity_untracked_files_queue_all: typing.Callable[[], T_Result],
        integrity_untracked_files: typing.Callable[[], T_Result],
        integrity_untracked_refresh: typing.Callable[[], T_Result],
        integrity_missing_files_queue_all: typing.Callable[[], T_Result],
        integrity_missing_files: typing.Callable[[], T_Result],
        integrity_missing_files_refresh: typing.Callable[[], T_Result],
        integrity_checksum_files: typing.Callable[[], T_Result],
        integrity_checksum_files_refresh: typing.Callable[[], T_Result],
        integrity_delete_report_type: typing.Callable[[], T_Result],
        integrity_delete_reports: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobName.ASSET_DELETE:
            return asset_delete()
        if self is JobName.ASSET_DELETE_CHECK:
            return asset_delete_check()
        if self is JobName.ASSET_DETECT_FACES_QUEUE_ALL:
            return asset_detect_faces_queue_all()
        if self is JobName.ASSET_DETECT_FACES:
            return asset_detect_faces()
        if self is JobName.ASSET_DETECT_DUPLICATES_QUEUE_ALL:
            return asset_detect_duplicates_queue_all()
        if self is JobName.ASSET_DETECT_DUPLICATES:
            return asset_detect_duplicates()
        if self is JobName.ASSET_EDIT_THUMBNAIL_GENERATION:
            return asset_edit_thumbnail_generation()
        if self is JobName.ASSET_ENCODE_VIDEO_QUEUE_ALL:
            return asset_encode_video_queue_all()
        if self is JobName.ASSET_ENCODE_VIDEO:
            return asset_encode_video()
        if self is JobName.ASSET_EMPTY_TRASH:
            return asset_empty_trash()
        if self is JobName.ASSET_EXTRACT_METADATA_QUEUE_ALL:
            return asset_extract_metadata_queue_all()
        if self is JobName.ASSET_EXTRACT_METADATA:
            return asset_extract_metadata()
        if self is JobName.ASSET_FILE_MIGRATION:
            return asset_file_migration()
        if self is JobName.ASSET_GENERATE_THUMBNAILS_QUEUE_ALL:
            return asset_generate_thumbnails_queue_all()
        if self is JobName.ASSET_GENERATE_THUMBNAILS:
            return asset_generate_thumbnails()
        if self is JobName.AUDIT_TABLE_CLEANUP:
            return audit_table_cleanup()
        if self is JobName.DATABASE_BACKUP:
            return database_backup()
        if self is JobName.FACIAL_RECOGNITION_QUEUE_ALL:
            return facial_recognition_queue_all()
        if self is JobName.FACIAL_RECOGNITION:
            return facial_recognition()
        if self is JobName.FILE_DELETE:
            return file_delete()
        if self is JobName.FILE_MIGRATION_QUEUE_ALL:
            return file_migration_queue_all()
        if self is JobName.LIBRARY_DELETE_CHECK:
            return library_delete_check()
        if self is JobName.LIBRARY_DELETE:
            return library_delete()
        if self is JobName.LIBRARY_REMOVE_ASSET:
            return library_remove_asset()
        if self is JobName.LIBRARY_SCAN_ASSETS_QUEUE_ALL:
            return library_scan_assets_queue_all()
        if self is JobName.LIBRARY_SYNC_ASSETS:
            return library_sync_assets()
        if self is JobName.LIBRARY_SYNC_FILES_QUEUE_ALL:
            return library_sync_files_queue_all()
        if self is JobName.LIBRARY_SYNC_FILES:
            return library_sync_files()
        if self is JobName.LIBRARY_SCAN_QUEUE_ALL:
            return library_scan_queue_all()
        if self is JobName.HLS_SESSION_CLEANUP:
            return hls_session_cleanup()
        if self is JobName.MEMORY_CLEANUP:
            return memory_cleanup()
        if self is JobName.MEMORY_GENERATE:
            return memory_generate()
        if self is JobName.NOTIFICATIONS_CLEANUP:
            return notifications_cleanup()
        if self is JobName.NOTIFY_USER_SIGNUP:
            return notify_user_signup()
        if self is JobName.NOTIFY_ALBUM_INVITE:
            return notify_album_invite()
        if self is JobName.NOTIFY_ALBUM_UPDATE:
            return notify_album_update()
        if self is JobName.USER_DELETE:
            return user_delete()
        if self is JobName.USER_DELETE_CHECK:
            return user_delete_check()
        if self is JobName.USER_SYNC_USAGE:
            return user_sync_usage()
        if self is JobName.PERSON_CLEANUP:
            return person_cleanup()
        if self is JobName.PERSON_FILE_MIGRATION:
            return person_file_migration()
        if self is JobName.PERSON_GENERATE_THUMBNAIL:
            return person_generate_thumbnail()
        if self is JobName.SESSION_CLEANUP:
            return session_cleanup()
        if self is JobName.SEND_MAIL:
            return send_mail()
        if self is JobName.SIDECAR_QUEUE_ALL:
            return sidecar_queue_all()
        if self is JobName.SIDECAR_CHECK:
            return sidecar_check()
        if self is JobName.SIDECAR_WRITE:
            return sidecar_write()
        if self is JobName.SMART_SEARCH_QUEUE_ALL:
            return smart_search_queue_all()
        if self is JobName.SMART_SEARCH:
            return smart_search()
        if self is JobName.STORAGE_TEMPLATE_MIGRATION:
            return storage_template_migration()
        if self is JobName.STORAGE_TEMPLATE_MIGRATION_SINGLE:
            return storage_template_migration_single()
        if self is JobName.TAG_CLEANUP:
            return tag_cleanup()
        if self is JobName.VERSION_CHECK:
            return version_check()
        if self is JobName.OCR_QUEUE_ALL:
            return ocr_queue_all()
        if self is JobName.OCR:
            return ocr()
        if self is JobName.WORKFLOW_ASSET_TRIGGER:
            return workflow_asset_trigger()
        if self is JobName.INTEGRITY_UNTRACKED_FILES_QUEUE_ALL:
            return integrity_untracked_files_queue_all()
        if self is JobName.INTEGRITY_UNTRACKED_FILES:
            return integrity_untracked_files()
        if self is JobName.INTEGRITY_UNTRACKED_REFRESH:
            return integrity_untracked_refresh()
        if self is JobName.INTEGRITY_MISSING_FILES_QUEUE_ALL:
            return integrity_missing_files_queue_all()
        if self is JobName.INTEGRITY_MISSING_FILES:
            return integrity_missing_files()
        if self is JobName.INTEGRITY_MISSING_FILES_REFRESH:
            return integrity_missing_files_refresh()
        if self is JobName.INTEGRITY_CHECKSUM_FILES:
            return integrity_checksum_files()
        if self is JobName.INTEGRITY_CHECKSUM_FILES_REFRESH:
            return integrity_checksum_files_refresh()
        if self is JobName.INTEGRITY_DELETE_REPORT_TYPE:
            return integrity_delete_report_type()
        if self is JobName.INTEGRITY_DELETE_REPORTS:
            return integrity_delete_reports()
