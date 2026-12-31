

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OperationKind(enum.StrEnum):
    EUICC_PACKAGE = "euicc-package"
    PROFILE_DOWNLOAD_TRIGGER = "profile-download-trigger"
    IPA_EUICC_DATA = "ipa-euicc-data"

    def visit(
        self,
        euicc_package: typing.Callable[[], T_Result],
        profile_download_trigger: typing.Callable[[], T_Result],
        ipa_euicc_data: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OperationKind.EUICC_PACKAGE:
            return euicc_package()
        if self is OperationKind.PROFILE_DOWNLOAD_TRIGGER:
            return profile_download_trigger()
        if self is OperationKind.IPA_EUICC_DATA:
            return ipa_euicc_data()
