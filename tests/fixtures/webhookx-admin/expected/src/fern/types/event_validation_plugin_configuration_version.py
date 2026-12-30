

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventValidationPluginConfigurationVersion(enum.StrEnum):
    """
    The JSON Schema version used to validate request payloads.
    """

    DRAFT04 = "draft-04"
    DRAFT06 = "draft-06"
    DRAFT07 = "draft-07"
    DRAFT201909 = "draft-2019-09"
    DRAFT202012 = "draft-2020-12"
    OPENAPI30 = "openapi-3.0"

    def visit(
        self,
        draft04: typing.Callable[[], T_Result],
        draft06: typing.Callable[[], T_Result],
        draft07: typing.Callable[[], T_Result],
        draft201909: typing.Callable[[], T_Result],
        draft202012: typing.Callable[[], T_Result],
        openapi30: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventValidationPluginConfigurationVersion.DRAFT04:
            return draft04()
        if self is EventValidationPluginConfigurationVersion.DRAFT06:
            return draft06()
        if self is EventValidationPluginConfigurationVersion.DRAFT07:
            return draft07()
        if self is EventValidationPluginConfigurationVersion.DRAFT201909:
            return draft201909()
        if self is EventValidationPluginConfigurationVersion.DRAFT202012:
            return draft202012()
        if self is EventValidationPluginConfigurationVersion.OPENAPI30:
            return openapi30()
