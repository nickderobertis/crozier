

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeModifier(enum.StrEnum):
    """
    For expressions such as "around 2 pm".
    """

    NO_MOD = "NO_MOD"
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    ON_OR_BEFORE = "ON_OR_BEFORE"
    ON_OR_AFTER = "ON_OR_AFTER"
    LESS_THAN = "LESS_THAN"
    MORE_THAN = "MORE_THAN"
    EQUAL_OR_LESS = "EQUAL_OR_LESS"
    EQUAL_OR_MORE = "EQUAL_OR_MORE"
    START = "START"
    MID = "MID"
    END = "END"
    APPROX = "APPROX"
    ADD = "ADD"
    SUBTRACT = "SUBTRACT"

    def visit(
        self,
        no_mod: typing.Callable[[], T_Result],
        before: typing.Callable[[], T_Result],
        after: typing.Callable[[], T_Result],
        on_or_before: typing.Callable[[], T_Result],
        on_or_after: typing.Callable[[], T_Result],
        less_than: typing.Callable[[], T_Result],
        more_than: typing.Callable[[], T_Result],
        equal_or_less: typing.Callable[[], T_Result],
        equal_or_more: typing.Callable[[], T_Result],
        start: typing.Callable[[], T_Result],
        mid: typing.Callable[[], T_Result],
        end: typing.Callable[[], T_Result],
        approx: typing.Callable[[], T_Result],
        add: typing.Callable[[], T_Result],
        subtract: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.NO_MOD:
            return no_mod()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.BEFORE:
            return before()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.AFTER:
            return after()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.ON_OR_BEFORE:
            return on_or_before()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.ON_OR_AFTER:
            return on_or_after()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.LESS_THAN:
            return less_than()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.MORE_THAN:
            return more_than()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.EQUAL_OR_LESS:
            return equal_or_less()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.EQUAL_OR_MORE:
            return equal_or_more()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.START:
            return start()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.MID:
            return mid()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.END:
            return end()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.APPROX:
            return approx()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.ADD:
            return add()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeModifier.SUBTRACT:
            return subtract()
