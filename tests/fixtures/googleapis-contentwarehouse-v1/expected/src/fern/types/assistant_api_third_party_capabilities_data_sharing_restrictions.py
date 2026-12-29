

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiThirdPartyCapabilitiesDataSharingRestrictions(enum.StrEnum):
    """
    Restrictions for the device to share any data with third party apps. See details in go/atv-dsc.
    """

    DEFAULT_NO_DATA_SHARING_RESTRICTION = "DEFAULT_NO_DATA_SHARING_RESTRICTION"
    NO_SHARING_ALLOWED_WITH_THIRD_PARTY = "NO_SHARING_ALLOWED_WITH_THIRD_PARTY"
    SHARING_STATUS_NOT_SET = "SHARING_STATUS_NOT_SET"
    NO_SHARING_ALLOWED_WITH_THIRD_PARTY_FROM_OOBE = "NO_SHARING_ALLOWED_WITH_THIRD_PARTY_FROM_OOBE"

    def visit(
        self,
        default_no_data_sharing_restriction: typing.Callable[[], T_Result],
        no_sharing_allowed_with_third_party: typing.Callable[[], T_Result],
        sharing_status_not_set: typing.Callable[[], T_Result],
        no_sharing_allowed_with_third_party_from_oobe: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiThirdPartyCapabilitiesDataSharingRestrictions.DEFAULT_NO_DATA_SHARING_RESTRICTION:
            return default_no_data_sharing_restriction()
        if self is AssistantApiThirdPartyCapabilitiesDataSharingRestrictions.NO_SHARING_ALLOWED_WITH_THIRD_PARTY:
            return no_sharing_allowed_with_third_party()
        if self is AssistantApiThirdPartyCapabilitiesDataSharingRestrictions.SHARING_STATUS_NOT_SET:
            return sharing_status_not_set()
        if (
            self
            is AssistantApiThirdPartyCapabilitiesDataSharingRestrictions.NO_SHARING_ALLOWED_WITH_THIRD_PARTY_FROM_OOBE
        ):
            return no_sharing_allowed_with_third_party_from_oobe()
