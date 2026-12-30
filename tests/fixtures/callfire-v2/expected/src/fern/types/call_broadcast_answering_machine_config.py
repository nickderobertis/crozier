

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallBroadcastAnsweringMachineConfig(enum.StrEnum):
    """
    Specifies which action should be taken if answering machine was detected, default value: AM_AND_LIVE. Available values: AM_ONLY - run AMD (Answering Machine Detection), hang up if LA (Live Answer); AM_AND_LIVE - run AMD, play separate live vs. machine sound; LIVE_WITH_AMD, run AMD, hang up if machine answers; LIVE_IMMEDIATE - no AMD, play live sound immediately
    """

    AM_ONLY = "AM_ONLY"
    AM_AND_LIVE = "AM_AND_LIVE"
    LIVE_WITH_AMD = "LIVE_WITH_AMD"
    LIVE_IMMEDIATE = "LIVE_IMMEDIATE"

    def visit(
        self,
        am_only: typing.Callable[[], T_Result],
        am_and_live: typing.Callable[[], T_Result],
        live_with_amd: typing.Callable[[], T_Result],
        live_immediate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CallBroadcastAnsweringMachineConfig.AM_ONLY:
            return am_only()
        if self is CallBroadcastAnsweringMachineConfig.AM_AND_LIVE:
            return am_and_live()
        if self is CallBroadcastAnsweringMachineConfig.LIVE_WITH_AMD:
            return live_with_amd()
        if self is CallBroadcastAnsweringMachineConfig.LIVE_IMMEDIATE:
            return live_immediate()
