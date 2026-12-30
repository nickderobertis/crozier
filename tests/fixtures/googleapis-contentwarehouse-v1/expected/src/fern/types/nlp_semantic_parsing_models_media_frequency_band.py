

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaFrequencyBand(enum.StrEnum):
    """
    The broadcast band used by the radio station.
    """

    AM = "AM"
    FM = "FM"
    DAB = "DAB"
    UNSET = "UNSET"

    def visit(
        self,
        am: typing.Callable[[], T_Result],
        fm: typing.Callable[[], T_Result],
        dab: typing.Callable[[], T_Result],
        unset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaFrequencyBand.AM:
            return am()
        if self is NlpSemanticParsingModelsMediaFrequencyBand.FM:
            return fm()
        if self is NlpSemanticParsingModelsMediaFrequencyBand.DAB:
            return dab()
        if self is NlpSemanticParsingModelsMediaFrequencyBand.UNSET:
            return unset()
