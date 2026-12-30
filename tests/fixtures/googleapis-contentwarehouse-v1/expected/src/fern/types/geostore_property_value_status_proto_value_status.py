

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePropertyValueStatusProtoValueStatus(enum.StrEnum):
    """
    `value_status` specifies whether the feature has a value for the property. This should always be set to something other than the default value (`PROPERTY_VALUE_STATUS_UNSPECIFIED`).
    """

    PROPERTY_VALUE_STATUS_UNSPECIFIED = "PROPERTY_VALUE_STATUS_UNSPECIFIED"
    HAS_NO_VALUE = "HAS_NO_VALUE"
    HAS_UNKNOWN_VALUE = "HAS_UNKNOWN_VALUE"

    def visit(
        self,
        property_value_status_unspecified: typing.Callable[[], T_Result],
        has_no_value: typing.Callable[[], T_Result],
        has_unknown_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePropertyValueStatusProtoValueStatus.PROPERTY_VALUE_STATUS_UNSPECIFIED:
            return property_value_status_unspecified()
        if self is GeostorePropertyValueStatusProtoValueStatus.HAS_NO_VALUE:
            return has_no_value()
        if self is GeostorePropertyValueStatusProtoValueStatus.HAS_UNKNOWN_VALUE:
            return has_unknown_value()
