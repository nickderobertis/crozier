

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LineageRelation(enum.StrEnum):
    """
    How one run depends on another. Recorded from resolved configurations, never inferred from names.
    """

    PA_SURROGATE = "pa_surrogate"
    DPD_MODEL = "dpd_model"
    RETRY_OF = "retry_of"
    MEASURED_PLAYBACK = "measured_playback"
    PA_MODEL = "pa_model"
    INITIALISED_FROM = "initialised_from"

    def visit(
        self,
        pa_surrogate: typing.Callable[[], T_Result],
        dpd_model: typing.Callable[[], T_Result],
        retry_of: typing.Callable[[], T_Result],
        measured_playback: typing.Callable[[], T_Result],
        pa_model: typing.Callable[[], T_Result],
        initialised_from: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LineageRelation.PA_SURROGATE:
            return pa_surrogate()
        if self is LineageRelation.DPD_MODEL:
            return dpd_model()
        if self is LineageRelation.RETRY_OF:
            return retry_of()
        if self is LineageRelation.MEASURED_PLAYBACK:
            return measured_playback()
        if self is LineageRelation.PA_MODEL:
            return pa_model()
        if self is LineageRelation.INITIALISED_FROM:
            return initialised_from()
