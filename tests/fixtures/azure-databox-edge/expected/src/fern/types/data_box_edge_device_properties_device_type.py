

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataBoxEdgeDevicePropertiesDeviceType(enum.StrEnum):
    """
    The type of the Data Box Edge/Gateway device.
    """

    DATA_BOX_EDGE_DEVICE = "DataBoxEdgeDevice"

    def visit(self, data_box_edge_device: typing.Callable[[], T_Result]) -> T_Result:
        if self is DataBoxEdgeDevicePropertiesDeviceType.DATA_BOX_EDGE_DEVICE:
            return data_box_edge_device()
