

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataInvitationStatus(enum.StrEnum):
    """
    Populated for all contacts. Only set if had_past_hangout_state == HAD_PAST_HANGOUT. INVITATION_NEEDED is not a valid value because there already is a past hangout, which means either the invitation is still pending or it’s been accepted.
    """

    UNKNOWN_INVITATION_STATUS = "UNKNOWN_INVITATION_STATUS"
    PENDING_INVITATION = "PENDING_INVITATION"
    ACCEPTED_INVITATION = "ACCEPTED_INVITATION"
    INVITATION_NEEDED = "INVITATION_NEEDED"

    def visit(
        self,
        unknown_invitation_status: typing.Callable[[], T_Result],
        pending_invitation: typing.Callable[[], T_Result],
        accepted_invitation: typing.Callable[[], T_Result],
        invitation_needed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataInvitationStatus.UNKNOWN_INVITATION_STATUS:
            return unknown_invitation_status()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataInvitationStatus.PENDING_INVITATION:
            return pending_invitation()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataInvitationStatus.ACCEPTED_INVITATION:
            return accepted_invitation()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataInvitationStatus.INVITATION_NEEDED:
            return invitation_needed()
