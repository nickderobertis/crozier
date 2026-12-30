

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataHideType(enum.StrEnum):
    """
    If this field is not set, the person is visible (implicit).
    """

    HIDE_TYPE_UNSPECIFIED = "HIDE_TYPE_UNSPECIFIED"
    HIDDEN = "HIDDEN"

    def visit(
        self, hide_type_unspecified: typing.Callable[[], T_Result], hidden: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataHideType.HIDE_TYPE_UNSPECIFIED:
            return hide_type_unspecified()
        if self is SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataHideType.HIDDEN:
            return hidden()
