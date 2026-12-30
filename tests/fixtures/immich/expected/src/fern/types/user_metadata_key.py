

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserMetadataKey(enum.StrEnum):
    """
    User metadata key
    """

    PREFERENCES = "preferences"
    LICENSE = "license"
    ONBOARDING = "onboarding"

    def visit(
        self,
        preferences: typing.Callable[[], T_Result],
        license: typing.Callable[[], T_Result],
        onboarding: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserMetadataKey.PREFERENCES:
            return preferences()
        if self is UserMetadataKey.LICENSE:
            return license()
        if self is UserMetadataKey.ONBOARDING:
            return onboarding()
