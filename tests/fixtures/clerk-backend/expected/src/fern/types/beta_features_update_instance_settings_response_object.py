

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BetaFeaturesUpdateInstanceSettingsResponseObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    INSTANCE_SETTINGS = "instance_settings"

    def visit(self, instance_settings: typing.Callable[[], T_Result]) -> T_Result:
        if self is BetaFeaturesUpdateInstanceSettingsResponseObject.INSTANCE_SETTINGS:
            return instance_settings()
