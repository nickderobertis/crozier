

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProcessorResponseCvvCode(enum.StrEnum):
    """
    The card verification value code for for Visa, Discover, Mastercard, or American Express.
    """

    E = "E"
    I = "I"
    M = "M"
    N = "N"
    P = "P"
    S = "S"
    U = "U"
    X = "X"
    ALL_OTHERS = "All others"
    ZERO = "0"
    ONE = "1"
    TWO = "2"
    THREE = "3"
    FOUR = "4"

    def visit(
        self,
        e: typing.Callable[[], T_Result],
        i: typing.Callable[[], T_Result],
        m: typing.Callable[[], T_Result],
        n: typing.Callable[[], T_Result],
        p: typing.Callable[[], T_Result],
        s: typing.Callable[[], T_Result],
        u: typing.Callable[[], T_Result],
        x: typing.Callable[[], T_Result],
        all_others: typing.Callable[[], T_Result],
        zero: typing.Callable[[], T_Result],
        one: typing.Callable[[], T_Result],
        two: typing.Callable[[], T_Result],
        three: typing.Callable[[], T_Result],
        four: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProcessorResponseCvvCode.E:
            return e()
        if self is ProcessorResponseCvvCode.I:
            return i()
        if self is ProcessorResponseCvvCode.M:
            return m()
        if self is ProcessorResponseCvvCode.N:
            return n()
        if self is ProcessorResponseCvvCode.P:
            return p()
        if self is ProcessorResponseCvvCode.S:
            return s()
        if self is ProcessorResponseCvvCode.U:
            return u()
        if self is ProcessorResponseCvvCode.X:
            return x()
        if self is ProcessorResponseCvvCode.ALL_OTHERS:
            return all_others()
        if self is ProcessorResponseCvvCode.ZERO:
            return zero()
        if self is ProcessorResponseCvvCode.ONE:
            return one()
        if self is ProcessorResponseCvvCode.TWO:
            return two()
        if self is ProcessorResponseCvvCode.THREE:
            return three()
        if self is ProcessorResponseCvvCode.FOUR:
            return four()
