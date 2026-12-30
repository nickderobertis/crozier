

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContactVisibilityItem(enum.StrEnum):
    CONTACT_VISIBILITY_UNSPECIFIED = "CONTACT_VISIBILITY_UNSPECIFIED"
    VISIBLE_TO_GUEST = "VISIBLE_TO_GUEST"

    def visit(
        self,
        contact_visibility_unspecified: typing.Callable[[], T_Result],
        visible_to_guest: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContactVisibilityItem.CONTACT_VISIBILITY_UNSPECIFIED
        ):
            return contact_visibility_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContactVisibilityItem.VISIBLE_TO_GUEST:
            return visible_to_guest()
