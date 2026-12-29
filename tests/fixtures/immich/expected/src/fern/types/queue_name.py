

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueueName(enum.StrEnum):
    """
    Queue name
    """

    THUMBNAIL_GENERATION = "thumbnailGeneration"
    METADATA_EXTRACTION = "metadataExtraction"
    VIDEO_CONVERSION = "videoConversion"
    FACE_DETECTION = "faceDetection"
    FACIAL_RECOGNITION = "facialRecognition"
    SMART_SEARCH = "smartSearch"
    DUPLICATE_DETECTION = "duplicateDetection"
    BACKGROUND_TASK = "backgroundTask"
    STORAGE_TEMPLATE_MIGRATION = "storageTemplateMigration"
    MIGRATION = "migration"
    SEARCH = "search"
    SIDECAR = "sidecar"
    LIBRARY = "library"
    NOTIFICATIONS = "notifications"
    BACKUP_DATABASE = "backupDatabase"
    OCR = "ocr"
    WORKFLOW = "workflow"
    INTEGRITY_CHECK = "integrityCheck"
    EDITOR = "editor"

    def visit(
        self,
        thumbnail_generation: typing.Callable[[], T_Result],
        metadata_extraction: typing.Callable[[], T_Result],
        video_conversion: typing.Callable[[], T_Result],
        face_detection: typing.Callable[[], T_Result],
        facial_recognition: typing.Callable[[], T_Result],
        smart_search: typing.Callable[[], T_Result],
        duplicate_detection: typing.Callable[[], T_Result],
        background_task: typing.Callable[[], T_Result],
        storage_template_migration: typing.Callable[[], T_Result],
        migration: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
        sidecar: typing.Callable[[], T_Result],
        library: typing.Callable[[], T_Result],
        notifications: typing.Callable[[], T_Result],
        backup_database: typing.Callable[[], T_Result],
        ocr: typing.Callable[[], T_Result],
        workflow: typing.Callable[[], T_Result],
        integrity_check: typing.Callable[[], T_Result],
        editor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QueueName.THUMBNAIL_GENERATION:
            return thumbnail_generation()
        if self is QueueName.METADATA_EXTRACTION:
            return metadata_extraction()
        if self is QueueName.VIDEO_CONVERSION:
            return video_conversion()
        if self is QueueName.FACE_DETECTION:
            return face_detection()
        if self is QueueName.FACIAL_RECOGNITION:
            return facial_recognition()
        if self is QueueName.SMART_SEARCH:
            return smart_search()
        if self is QueueName.DUPLICATE_DETECTION:
            return duplicate_detection()
        if self is QueueName.BACKGROUND_TASK:
            return background_task()
        if self is QueueName.STORAGE_TEMPLATE_MIGRATION:
            return storage_template_migration()
        if self is QueueName.MIGRATION:
            return migration()
        if self is QueueName.SEARCH:
            return search()
        if self is QueueName.SIDECAR:
            return sidecar()
        if self is QueueName.LIBRARY:
            return library()
        if self is QueueName.NOTIFICATIONS:
            return notifications()
        if self is QueueName.BACKUP_DATABASE:
            return backup_database()
        if self is QueueName.OCR:
            return ocr()
        if self is QueueName.WORKFLOW:
            return workflow()
        if self is QueueName.INTEGRITY_CHECK:
            return integrity_check()
        if self is QueueName.EDITOR:
            return editor()
