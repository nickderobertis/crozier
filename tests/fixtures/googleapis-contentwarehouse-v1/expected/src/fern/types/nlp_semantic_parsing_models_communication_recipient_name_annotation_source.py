

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource(enum.StrEnum):
    """
    Deprecated in favor of recipient.contact.name_annotation_source.
    """

    UNKNOWN_NAME_ANNOTATOR = "UNKNOWN_NAME_ANNOTATOR"
    FOCUS_NAME = "FOCUS_NAME"
    DEVICE_CONTACT = "DEVICE_CONTACT"
    SAFT_PERSON = "SAFT_PERSON"
    NAME_DETECTION_PERSON = "NAME_DETECTION_PERSON"
    NAME_PERSON = "NAME_PERSON"
    MANUAL_RULES = "MANUAL_RULES"
    SAFT_POS = "SAFT_POS"
    TEXT = "TEXT"

    def visit(
        self,
        unknown_name_annotator: typing.Callable[[], T_Result],
        focus_name: typing.Callable[[], T_Result],
        device_contact: typing.Callable[[], T_Result],
        saft_person: typing.Callable[[], T_Result],
        name_detection_person: typing.Callable[[], T_Result],
        name_person: typing.Callable[[], T_Result],
        manual_rules: typing.Callable[[], T_Result],
        saft_pos: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.UNKNOWN_NAME_ANNOTATOR:
            return unknown_name_annotator()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.FOCUS_NAME:
            return focus_name()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.DEVICE_CONTACT:
            return device_contact()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.SAFT_PERSON:
            return saft_person()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.NAME_DETECTION_PERSON:
            return name_detection_person()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.NAME_PERSON:
            return name_person()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.MANUAL_RULES:
            return manual_rules()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.SAFT_POS:
            return saft_pos()
        if self is NlpSemanticParsingModelsCommunicationRecipientNameAnnotationSource.TEXT:
            return text()
