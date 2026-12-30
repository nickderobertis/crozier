

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistoryQuotaEnforcementStatus(
    enum.StrEnum
):
    UNKNOWN_QUOTA_ENFORCEMENT_STATUS = "UNKNOWN_QUOTA_ENFORCEMENT_STATUS"
    ENFORCED = "ENFORCED"
    NOT_ENFORCED = "NOT_ENFORCED"
    NOT_APPLICABLE = "NOT_APPLICABLE"

    def visit(
        self,
        unknown_quota_enforcement_status: typing.Callable[[], T_Result],
        enforced: typing.Callable[[], T_Result],
        not_enforced: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistoryQuotaEnforcementStatus.UNKNOWN_QUOTA_ENFORCEMENT_STATUS
        ):
            return unknown_quota_enforcement_status()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistoryQuotaEnforcementStatus.ENFORCED
        ):
            return enforced()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistoryQuotaEnforcementStatus.NOT_ENFORCED
        ):
            return not_enforced()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistoryQuotaEnforcementStatus.NOT_APPLICABLE
        ):
            return not_applicable()
