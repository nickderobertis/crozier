

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookEvent(enum.StrEnum):
    """
    Name of the event that will trigger this webhook.
    """

    RUN_STAT_ALL = "RunStat_All"
    RUN_STAT_STBY = "RunStat_Stby"
    RUN_STAT_RDY = "RunStat_Rdy"
    RUN_STAT_RUN = "RunStat_Run"
    RUN_STAT_PAUSE = "RunStat_Pause"
    RUN_STAT_ERR = "RunStat_Err"
    MSG_ALL = "Msg_All"
    MSG_ERR = "Msg_Err"
    MSG_WARN = "Msg_Warn"
    MSG_INFO = "Msg_Info"

    def visit(
        self,
        run_stat_all: typing.Callable[[], T_Result],
        run_stat_stby: typing.Callable[[], T_Result],
        run_stat_rdy: typing.Callable[[], T_Result],
        run_stat_run: typing.Callable[[], T_Result],
        run_stat_pause: typing.Callable[[], T_Result],
        run_stat_err: typing.Callable[[], T_Result],
        msg_all: typing.Callable[[], T_Result],
        msg_err: typing.Callable[[], T_Result],
        msg_warn: typing.Callable[[], T_Result],
        msg_info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebhookEvent.RUN_STAT_ALL:
            return run_stat_all()
        if self is WebhookEvent.RUN_STAT_STBY:
            return run_stat_stby()
        if self is WebhookEvent.RUN_STAT_RDY:
            return run_stat_rdy()
        if self is WebhookEvent.RUN_STAT_RUN:
            return run_stat_run()
        if self is WebhookEvent.RUN_STAT_PAUSE:
            return run_stat_pause()
        if self is WebhookEvent.RUN_STAT_ERR:
            return run_stat_err()
        if self is WebhookEvent.MSG_ALL:
            return msg_all()
        if self is WebhookEvent.MSG_ERR:
            return msg_err()
        if self is WebhookEvent.MSG_WARN:
            return msg_warn()
        if self is WebhookEvent.MSG_INFO:
            return msg_info()
