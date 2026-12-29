

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HardwareCostEntrySourceKind(enum.StrEnum):
    OPERATION_COUNT = "operation_count"
    CPU_REFERENCE_TIMING = "cpu_reference_timing"
    FPGA_SYNTHESIS = "fpga_synthesis"
    FPGA_BOARD_MEASUREMENT = "fpga_board_measurement"
    ASIC_SYNTHESIS = "asic_synthesis"
    POST_LAYOUT_SIMULATION = "post_layout_simulation"
    CHIP_MEASUREMENT = "chip_measurement"

    def visit(
        self,
        operation_count: typing.Callable[[], T_Result],
        cpu_reference_timing: typing.Callable[[], T_Result],
        fpga_synthesis: typing.Callable[[], T_Result],
        fpga_board_measurement: typing.Callable[[], T_Result],
        asic_synthesis: typing.Callable[[], T_Result],
        post_layout_simulation: typing.Callable[[], T_Result],
        chip_measurement: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HardwareCostEntrySourceKind.OPERATION_COUNT:
            return operation_count()
        if self is HardwareCostEntrySourceKind.CPU_REFERENCE_TIMING:
            return cpu_reference_timing()
        if self is HardwareCostEntrySourceKind.FPGA_SYNTHESIS:
            return fpga_synthesis()
        if self is HardwareCostEntrySourceKind.FPGA_BOARD_MEASUREMENT:
            return fpga_board_measurement()
        if self is HardwareCostEntrySourceKind.ASIC_SYNTHESIS:
            return asic_synthesis()
        if self is HardwareCostEntrySourceKind.POST_LAYOUT_SIMULATION:
            return post_layout_simulation()
        if self is HardwareCostEntrySourceKind.CHIP_MEASUREMENT:
            return chip_measurement()
