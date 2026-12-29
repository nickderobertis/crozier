

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType(enum.StrEnum):
    OTHER = "OTHER"
    J1772 = "J_1772"
    MENNEKES = "MENNEKES"
    CHADEMO = "CHADEMO"
    CCS_COMBO1 = "CCS_COMBO_1"
    CCS_COMBO2 = "CCS_COMBO_2"
    TESLA_ROADSTER = "TESLA_ROADSTER"
    TESLA_S_HPWC = "TESLA_S_HPWC"
    TESLA = "TESLA"
    GB_T = "GB_T"
    WALL_OUTLET = "WALL_OUTLET"

    def visit(
        self,
        other: typing.Callable[[], T_Result],
        j1772: typing.Callable[[], T_Result],
        mennekes: typing.Callable[[], T_Result],
        chademo: typing.Callable[[], T_Result],
        ccs_combo1: typing.Callable[[], T_Result],
        ccs_combo2: typing.Callable[[], T_Result],
        tesla_roadster: typing.Callable[[], T_Result],
        tesla_s_hpwc: typing.Callable[[], T_Result],
        tesla: typing.Callable[[], T_Result],
        gb_t: typing.Callable[[], T_Result],
        wall_outlet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.OTHER:
            return other()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.J1772:
            return j1772()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.MENNEKES:
            return mennekes()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.CHADEMO:
            return chademo()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.CCS_COMBO1:
            return ccs_combo1()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.CCS_COMBO2:
            return ccs_combo2()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.TESLA_ROADSTER:
            return tesla_roadster()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.TESLA_S_HPWC:
            return tesla_s_hpwc()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.TESLA:
            return tesla()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.GB_T:
            return gb_t()
        if self is NlpSemanticParsingLocalEvChargingStationConnectorConstraintConnectorType.WALL_OUTLET:
            return wall_outlet()
