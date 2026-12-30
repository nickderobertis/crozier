

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalLocationElementSource(enum.StrEnum):
    GRAMMAR = "GRAMMAR"
    QREF = "QREF"
    SAFT = "SAFT"
    GENIE = "GENIE"
    DIALOG = "DIALOG"
    NIMBLE = "NIMBLE"
    ATTENTIONAL_ENTITY = "ATTENTIONAL_ENTITY"
    LES = "LES"
    UNGROUNDED = "UNGROUNDED"

    def visit(
        self,
        grammar: typing.Callable[[], T_Result],
        qref: typing.Callable[[], T_Result],
        saft: typing.Callable[[], T_Result],
        genie: typing.Callable[[], T_Result],
        dialog: typing.Callable[[], T_Result],
        nimble: typing.Callable[[], T_Result],
        attentional_entity: typing.Callable[[], T_Result],
        les: typing.Callable[[], T_Result],
        ungrounded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalLocationElementSource.GRAMMAR:
            return grammar()
        if self is NlpSemanticParsingLocalLocationElementSource.QREF:
            return qref()
        if self is NlpSemanticParsingLocalLocationElementSource.SAFT:
            return saft()
        if self is NlpSemanticParsingLocalLocationElementSource.GENIE:
            return genie()
        if self is NlpSemanticParsingLocalLocationElementSource.DIALOG:
            return dialog()
        if self is NlpSemanticParsingLocalLocationElementSource.NIMBLE:
            return nimble()
        if self is NlpSemanticParsingLocalLocationElementSource.ATTENTIONAL_ENTITY:
            return attentional_entity()
        if self is NlpSemanticParsingLocalLocationElementSource.LES:
            return les()
        if self is NlpSemanticParsingLocalLocationElementSource.UNGROUNDED:
            return ungrounded()
