

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProcessorResponseAvsCode(enum.StrEnum):
    """
    The address verification code for Visa, Discover, Mastercard, or American Express transactions.
    """

    A = "A"
    B = "B"
    C = "C"
    D = "D"
    E = "E"
    F = "F"
    G = "G"
    I = "I"
    M = "M"
    N = "N"
    P = "P"
    R = "R"
    S = "S"
    U = "U"
    W = "W"
    X = "X"
    Y = "Y"
    Z = "Z"
    NULL = "Null"
    ZERO = "0"
    ONE = "1"
    TWO = "2"
    THREE = "3"
    FOUR = "4"

    def visit(
        self,
        a: typing.Callable[[], T_Result],
        b: typing.Callable[[], T_Result],
        c: typing.Callable[[], T_Result],
        d: typing.Callable[[], T_Result],
        e: typing.Callable[[], T_Result],
        f: typing.Callable[[], T_Result],
        g: typing.Callable[[], T_Result],
        i: typing.Callable[[], T_Result],
        m: typing.Callable[[], T_Result],
        n: typing.Callable[[], T_Result],
        p: typing.Callable[[], T_Result],
        r: typing.Callable[[], T_Result],
        s: typing.Callable[[], T_Result],
        u: typing.Callable[[], T_Result],
        w: typing.Callable[[], T_Result],
        x: typing.Callable[[], T_Result],
        y: typing.Callable[[], T_Result],
        z: typing.Callable[[], T_Result],
        null: typing.Callable[[], T_Result],
        zero: typing.Callable[[], T_Result],
        one: typing.Callable[[], T_Result],
        two: typing.Callable[[], T_Result],
        three: typing.Callable[[], T_Result],
        four: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProcessorResponseAvsCode.A:
            return a()
        if self is ProcessorResponseAvsCode.B:
            return b()
        if self is ProcessorResponseAvsCode.C:
            return c()
        if self is ProcessorResponseAvsCode.D:
            return d()
        if self is ProcessorResponseAvsCode.E:
            return e()
        if self is ProcessorResponseAvsCode.F:
            return f()
        if self is ProcessorResponseAvsCode.G:
            return g()
        if self is ProcessorResponseAvsCode.I:
            return i()
        if self is ProcessorResponseAvsCode.M:
            return m()
        if self is ProcessorResponseAvsCode.N:
            return n()
        if self is ProcessorResponseAvsCode.P:
            return p()
        if self is ProcessorResponseAvsCode.R:
            return r()
        if self is ProcessorResponseAvsCode.S:
            return s()
        if self is ProcessorResponseAvsCode.U:
            return u()
        if self is ProcessorResponseAvsCode.W:
            return w()
        if self is ProcessorResponseAvsCode.X:
            return x()
        if self is ProcessorResponseAvsCode.Y:
            return y()
        if self is ProcessorResponseAvsCode.Z:
            return z()
        if self is ProcessorResponseAvsCode.NULL:
            return null()
        if self is ProcessorResponseAvsCode.ZERO:
            return zero()
        if self is ProcessorResponseAvsCode.ONE:
            return one()
        if self is ProcessorResponseAvsCode.TWO:
            return two()
        if self is ProcessorResponseAvsCode.THREE:
            return three()
        if self is ProcessorResponseAvsCode.FOUR:
            return four()
