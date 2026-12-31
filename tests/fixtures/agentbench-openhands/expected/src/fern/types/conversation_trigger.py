

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConversationTrigger(enum.StrEnum):
    RESOLVER = "resolver"
    GUI = "gui"
    SUGGESTED_TASK = "suggested_task"
    OPENHANDS_API = "openhands_api"
    SLACK = "slack"
    MICROAGENT_MANAGEMENT = "microagent_management"
    JIRA = "jira"
    JIRA_DC = "jira_dc"
    LINEAR = "linear"

    def visit(
        self,
        resolver: typing.Callable[[], T_Result],
        gui: typing.Callable[[], T_Result],
        suggested_task: typing.Callable[[], T_Result],
        openhands_api: typing.Callable[[], T_Result],
        slack: typing.Callable[[], T_Result],
        microagent_management: typing.Callable[[], T_Result],
        jira: typing.Callable[[], T_Result],
        jira_dc: typing.Callable[[], T_Result],
        linear: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConversationTrigger.RESOLVER:
            return resolver()
        if self is ConversationTrigger.GUI:
            return gui()
        if self is ConversationTrigger.SUGGESTED_TASK:
            return suggested_task()
        if self is ConversationTrigger.OPENHANDS_API:
            return openhands_api()
        if self is ConversationTrigger.SLACK:
            return slack()
        if self is ConversationTrigger.MICROAGENT_MANAGEMENT:
            return microagent_management()
        if self is ConversationTrigger.JIRA:
            return jira()
        if self is ConversationTrigger.JIRA_DC:
            return jira_dc()
        if self is ConversationTrigger.LINEAR:
            return linear()
