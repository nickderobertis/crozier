

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonAttributeAttributeKey(enum.StrEnum):
    PERSON_ATTRIBUTE_UNKNOWN = "PERSON_ATTRIBUTE_UNKNOWN"
    REJECTED_CLEANUP_CARD_SUGGESTIONS = "REJECTED_CLEANUP_CARD_SUGGESTIONS"

    def visit(
        self,
        person_attribute_unknown: typing.Callable[[], T_Result],
        rejected_cleanup_card_suggestions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPersonAttributeAttributeKey.PERSON_ATTRIBUTE_UNKNOWN:
            return person_attribute_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonAttributeAttributeKey.REJECTED_CLEANUP_CARD_SUGGESTIONS:
            return rejected_cleanup_card_suggestions()
