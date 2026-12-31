

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PostureIntegrationProvider(enum.StrEnum):
    """
    The device posture provider.

    Required on POST requests, ignored on PATCH requests.
    """

    FALCON = "falcon"
    INTUNE = "intune"
    JAMFPRO = "jamfpro"
    KANDJI = "kandji"
    KOLIDE = "kolide"
    SENTINELONE = "sentinelone"

    def visit(
        self,
        falcon: typing.Callable[[], T_Result],
        intune: typing.Callable[[], T_Result],
        jamfpro: typing.Callable[[], T_Result],
        kandji: typing.Callable[[], T_Result],
        kolide: typing.Callable[[], T_Result],
        sentinelone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostureIntegrationProvider.FALCON:
            return falcon()
        if self is PostureIntegrationProvider.INTUNE:
            return intune()
        if self is PostureIntegrationProvider.JAMFPRO:
            return jamfpro()
        if self is PostureIntegrationProvider.KANDJI:
            return kandji()
        if self is PostureIntegrationProvider.KOLIDE:
            return kolide()
        if self is PostureIntegrationProvider.SENTINELONE:
            return sentinelone()
