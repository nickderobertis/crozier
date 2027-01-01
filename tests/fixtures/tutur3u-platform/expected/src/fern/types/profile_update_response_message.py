

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProfileUpdateResponseMessage(enum.StrEnum):
    PROFILE_UPDATED_SUCCESSFULLY = "Profile updated successfully"

    def visit(self, profile_updated_successfully: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProfileUpdateResponseMessage.PROFILE_UPDATED_SUCCESSFULLY:
            return profile_updated_successfully()
