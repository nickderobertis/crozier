

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationSettingsDomainsEnrollmentModesItem(enum.StrEnum):
    MANUAL_INVITATION = "manual_invitation"
    AUTOMATIC_INVITATION = "automatic_invitation"
    AUTOMATIC_SUGGESTION = "automatic_suggestion"

    def visit(
        self,
        manual_invitation: typing.Callable[[], T_Result],
        automatic_invitation: typing.Callable[[], T_Result],
        automatic_suggestion: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrganizationSettingsDomainsEnrollmentModesItem.MANUAL_INVITATION:
            return manual_invitation()
        if self is OrganizationSettingsDomainsEnrollmentModesItem.AUTOMATIC_INVITATION:
            return automatic_invitation()
        if self is OrganizationSettingsDomainsEnrollmentModesItem.AUTOMATIC_SUGGESTION:
            return automatic_suggestion()
