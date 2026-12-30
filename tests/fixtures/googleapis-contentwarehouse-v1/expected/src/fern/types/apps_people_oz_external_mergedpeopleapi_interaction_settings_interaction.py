

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiInteractionSettingsInteraction(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    INCOMING_CIRCLE_MEMBERSHIP = "INCOMING_CIRCLE_MEMBERSHIP"
    INCOMING_SOCIAL_EDGE = "INCOMING_SOCIAL_EDGE"
    INVITE_TO_EMAIL = "INVITE_TO_EMAIL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        incoming_circle_membership: typing.Callable[[], T_Result],
        incoming_social_edge: typing.Callable[[], T_Result],
        invite_to_email: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiInteractionSettingsInteraction.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiInteractionSettingsInteraction.INCOMING_CIRCLE_MEMBERSHIP:
            return incoming_circle_membership()
        if self is AppsPeopleOzExternalMergedpeopleapiInteractionSettingsInteraction.INCOMING_SOCIAL_EDGE:
            return incoming_social_edge()
        if self is AppsPeopleOzExternalMergedpeopleapiInteractionSettingsInteraction.INVITE_TO_EMAIL:
            return invite_to_email()
