

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClarificationKind(enum.StrEnum):
    """
    How one question is answered.

    ``choice`` offers a bounded set of declared options and admits exactly one of
    them verbatim as its answer; ``text`` admits free prose up to
    :data:`MAX_ANSWER_CHARS`. The two exhaust the vocabulary: a kind the renderer
    does not know is a question it cannot render, so the set is closed.
    """

    CHOICE = "choice"
    TEXT = "text"

    def visit(self, choice: typing.Callable[[], T_Result], text: typing.Callable[[], T_Result]) -> T_Result:
        if self is ClarificationKind.CHOICE:
            return choice()
        if self is ClarificationKind.TEXT:
            return text()
