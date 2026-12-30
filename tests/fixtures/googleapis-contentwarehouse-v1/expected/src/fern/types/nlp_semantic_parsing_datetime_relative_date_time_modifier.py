

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeRelativeDateTimeModifier(enum.StrEnum):
    """
    When a relative datetime which resolves into a range is being used as the endpoint of a range (begin_relative/end_relative), its begin/end will be taken accordingly unless this modifier indicates the opposite: begin_relative with relative range and modifier == AFTER means that its end will be taken as the beginning of the resulting range. Similarly, end_relative with a relative range and modifier == BEFORE means that its begin will be taken as the end of the resulting range. E.g. "after next month" will be a range with a begin_relative that will take the end of "next month" as its starting point (exclusive). values other than AFTER and BEFORE in the specific conditions explained here will be ignored and have no effect in the resolution of RelativeDateTimes.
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
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.NO_MOD:
            return no_mod()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.BEFORE:
            return before()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.AFTER:
            return after()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.ON_OR_BEFORE:
            return on_or_before()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.ON_OR_AFTER:
            return on_or_after()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.LESS_THAN:
            return less_than()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.MORE_THAN:
            return more_than()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.EQUAL_OR_LESS:
            return equal_or_less()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.EQUAL_OR_MORE:
            return equal_or_more()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.START:
            return start()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.MID:
            return mid()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.END:
            return end()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.APPROX:
            return approx()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.ADD:
            return add()
        if self is NlpSemanticParsingDatetimeRelativeDateTimeModifier.SUBTRACT:
            return subtract()
