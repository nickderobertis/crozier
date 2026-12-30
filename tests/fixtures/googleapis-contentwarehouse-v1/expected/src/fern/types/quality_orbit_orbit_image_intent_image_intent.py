

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityOrbitOrbitImageIntentImageIntent(enum.StrEnum):
    """
    Intent of this proto instance.
    """

    UNSPECIFIED_INTENT = "UNSPECIFIED_INTENT"
    HUMAN = "HUMAN"
    ANIMAL = "ANIMAL"
    HATEFUL_SYMBOL = "HATEFUL_SYMBOL"

    def visit(
        self,
        unspecified_intent: typing.Callable[[], T_Result],
        human: typing.Callable[[], T_Result],
        animal: typing.Callable[[], T_Result],
        hateful_symbol: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityOrbitOrbitImageIntentImageIntent.UNSPECIFIED_INTENT:
            return unspecified_intent()
        if self is QualityOrbitOrbitImageIntentImageIntent.HUMAN:
            return human()
        if self is QualityOrbitOrbitImageIntentImageIntent.ANIMAL:
            return animal()
        if self is QualityOrbitOrbitImageIntentImageIntent.HATEFUL_SYMBOL:
            return hateful_symbol()
