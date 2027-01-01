

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContactDataLayerNotReadyCode(enum.StrEnum):
    CONTACT_DATA_LAYER_NOT_READY = "CONTACT_DATA_LAYER_NOT_READY"

    def visit(self, contact_data_layer_not_ready: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContactDataLayerNotReadyCode.CONTACT_DATA_LAYER_NOT_READY:
            return contact_data_layer_not_ready()
