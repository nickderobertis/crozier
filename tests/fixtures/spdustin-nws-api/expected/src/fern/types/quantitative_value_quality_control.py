

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QuantitativeValueQualityControl(enum.StrEnum):
    """
    For values in observation records, the quality control flag from the MADIS system. The definitions of these flags can be found at https://madis.ncep.noaa.gov/madis_sfc_qc_notes.shtml
    """

    Z = "Z"
    C = "C"
    S = "S"
    V = "V"
    X = "X"
    Q = "Q"
    G = "G"
    B = "B"
    T = "T"

    def visit(
        self,
        z: typing.Callable[[], T_Result],
        c: typing.Callable[[], T_Result],
        s: typing.Callable[[], T_Result],
        v: typing.Callable[[], T_Result],
        x: typing.Callable[[], T_Result],
        q: typing.Callable[[], T_Result],
        g: typing.Callable[[], T_Result],
        b: typing.Callable[[], T_Result],
        t: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QuantitativeValueQualityControl.Z:
            return z()
        if self is QuantitativeValueQualityControl.C:
            return c()
        if self is QuantitativeValueQualityControl.S:
            return s()
        if self is QuantitativeValueQualityControl.V:
            return v()
        if self is QuantitativeValueQualityControl.X:
            return x()
        if self is QuantitativeValueQualityControl.Q:
            return q()
        if self is QuantitativeValueQualityControl.G:
            return g()
        if self is QuantitativeValueQualityControl.B:
            return b()
        if self is QuantitativeValueQualityControl.T:
            return t()
