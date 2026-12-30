

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoLimitedProfileSettingsDisableReason(enum.StrEnum):
    """
    Indicates why the limited profile has been disabled. Will be set iff the limited profile is disabled. Note: When mutating limited profiles, in order to disable them, MutateDataRequest.DisableLimitedProfile must be true. Currently, disables are only performed server-side, so this is read-only for clients.
    """

    DISABLE_REASON_UNSPECIFIED = "DISABLE_REASON_UNSPECIFIED"
    INCOMPATIBLE_NAME_ONLY_MUTATION = "INCOMPATIBLE_NAME_ONLY_MUTATION"
    NAME_ABUSE_VIOLATION = "NAME_ABUSE_VIOLATION"

    def visit(
        self,
        disable_reason_unspecified: typing.Callable[[], T_Result],
        incompatible_name_only_mutation: typing.Callable[[], T_Result],
        name_abuse_violation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoLimitedProfileSettingsDisableReason.DISABLE_REASON_UNSPECIFIED:
            return disable_reason_unspecified()
        if self is SocialGraphApiProtoLimitedProfileSettingsDisableReason.INCOMPATIBLE_NAME_ONLY_MUTATION:
            return incompatible_name_only_mutation()
        if self is SocialGraphApiProtoLimitedProfileSettingsDisableReason.NAME_ABUSE_VIOLATION:
            return name_abuse_violation()
