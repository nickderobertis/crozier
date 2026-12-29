

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem(enum.StrEnum):
    IOT = "IOT"
    ASA = "ASA"
    FUNCTIONS = "Functions"
    COGNITIVE = "Cognitive"

    def visit(
        self,
        iot: typing.Callable[[], T_Result],
        asa: typing.Callable[[], T_Result],
        functions: typing.Callable[[], T_Result],
        cognitive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem.IOT:
            return iot()
        if self is DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem.ASA:
            return asa()
        if self is DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem.FUNCTIONS:
            return functions()
        if self is DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem.COGNITIVE:
            return cognitive()
