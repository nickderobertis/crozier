

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeQuantityModifier(enum.StrEnum):
    """
    For internal use - DateTime subgrammar users should look at Duration.modifier. = MORE in [3 more days].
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
        if self is NlpSemanticParsingDatetimeQuantityModifier.NO_MOD:
            return no_mod()
        if self is NlpSemanticParsingDatetimeQuantityModifier.BEFORE:
            return before()
        if self is NlpSemanticParsingDatetimeQuantityModifier.AFTER:
            return after()
        if self is NlpSemanticParsingDatetimeQuantityModifier.ON_OR_BEFORE:
            return on_or_before()
        if self is NlpSemanticParsingDatetimeQuantityModifier.ON_OR_AFTER:
            return on_or_after()
        if self is NlpSemanticParsingDatetimeQuantityModifier.LESS_THAN:
            return less_than()
        if self is NlpSemanticParsingDatetimeQuantityModifier.MORE_THAN:
            return more_than()
        if self is NlpSemanticParsingDatetimeQuantityModifier.EQUAL_OR_LESS:
            return equal_or_less()
        if self is NlpSemanticParsingDatetimeQuantityModifier.EQUAL_OR_MORE:
            return equal_or_more()
        if self is NlpSemanticParsingDatetimeQuantityModifier.START:
            return start()
        if self is NlpSemanticParsingDatetimeQuantityModifier.MID:
            return mid()
        if self is NlpSemanticParsingDatetimeQuantityModifier.END:
            return end()
        if self is NlpSemanticParsingDatetimeQuantityModifier.APPROX:
            return approx()
        if self is NlpSemanticParsingDatetimeQuantityModifier.ADD:
            return add()
        if self is NlpSemanticParsingDatetimeQuantityModifier.SUBTRACT:
            return subtract()
