

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem(enum.StrEnum):
    UNKNOWN_FACE_ENROLLMENT_ERROR = "UNKNOWN_FACE_ENROLLMENT_ERROR"
    MISSING_FRONTAL_POSE = "MISSING_FRONTAL_POSE"
    FACE_NOT_DETECTED = "FACE_NOT_DETECTED"
    MULTIPLE_FACE_DETECTED = "MULTIPLE_FACE_DETECTED"
    FACE_WITHOUT_SIGNATURE = "FACE_WITHOUT_SIGNATURE"
    FACE_DETECTION_LOW_CONFIDENCE = "FACE_DETECTION_LOW_CONFIDENCE"
    FACE_LANDMARK_LOW_CONFIDENCE = "FACE_LANDMARK_LOW_CONFIDENCE"
    FACE_WITHOUT_CONFIDENCE = "FACE_WITHOUT_CONFIDENCE"
    FACE_TOO_SMALL = "FACE_TOO_SMALL"
    FAILED_TO_READ_IMAGE = "FAILED_TO_READ_IMAGE"
    FAILED_TO_DECODE_IMAGE = "FAILED_TO_DECODE_IMAGE"
    FACE_DETECTION_ERROR = "FACE_DETECTION_ERROR"
    FACE_WITHOUT_EMBEDDING_CONFIDENCE = "FACE_WITHOUT_EMBEDDING_CONFIDENCE"

    def visit(
        self,
        unknown_face_enrollment_error: typing.Callable[[], T_Result],
        missing_frontal_pose: typing.Callable[[], T_Result],
        face_not_detected: typing.Callable[[], T_Result],
        multiple_face_detected: typing.Callable[[], T_Result],
        face_without_signature: typing.Callable[[], T_Result],
        face_detection_low_confidence: typing.Callable[[], T_Result],
        face_landmark_low_confidence: typing.Callable[[], T_Result],
        face_without_confidence: typing.Callable[[], T_Result],
        face_too_small: typing.Callable[[], T_Result],
        failed_to_read_image: typing.Callable[[], T_Result],
        failed_to_decode_image: typing.Callable[[], T_Result],
        face_detection_error: typing.Callable[[], T_Result],
        face_without_embedding_confidence: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.UNKNOWN_FACE_ENROLLMENT_ERROR:
            return unknown_face_enrollment_error()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.MISSING_FRONTAL_POSE:
            return missing_frontal_pose()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_NOT_DETECTED:
            return face_not_detected()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.MULTIPLE_FACE_DETECTED:
            return multiple_face_detected()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_WITHOUT_SIGNATURE:
            return face_without_signature()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_DETECTION_LOW_CONFIDENCE:
            return face_detection_low_confidence()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_LANDMARK_LOW_CONFIDENCE:
            return face_landmark_low_confidence()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_WITHOUT_CONFIDENCE:
            return face_without_confidence()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_TOO_SMALL:
            return face_too_small()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FAILED_TO_READ_IMAGE:
            return failed_to_read_image()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FAILED_TO_DECODE_IMAGE:
            return failed_to_decode_image()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_DETECTION_ERROR:
            return face_detection_error()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem.FACE_WITHOUT_EMBEDDING_CONFIDENCE:
            return face_without_embedding_confidence()
