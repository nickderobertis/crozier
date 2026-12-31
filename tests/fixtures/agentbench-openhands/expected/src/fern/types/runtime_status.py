

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RuntimeStatus(enum.StrEnum):
    STATUS_STOPPED = "STATUS$STOPPED"
    STATUS_BUILDING_RUNTIME = "STATUS$BUILDING_RUNTIME"
    STATUS_STARTING_RUNTIME = "STATUS$STARTING_RUNTIME"
    STATUS_RUNTIME_STARTED = "STATUS$RUNTIME_STARTED"
    STATUS_SETTING_UP_WORKSPACE = "STATUS$SETTING_UP_WORKSPACE"
    STATUS_SETTING_UP_GIT_HOOKS = "STATUS$SETTING_UP_GIT_HOOKS"
    STATUS_READY = "STATUS$READY"
    STATUS_ERROR = "STATUS$ERROR"
    STATUS_ERROR_RUNTIME_DISCONNECTED = "STATUS$ERROR_RUNTIME_DISCONNECTED"
    STATUS_ERROR_LLM_AUTHENTICATION = "STATUS$ERROR_LLM_AUTHENTICATION"
    STATUS_ERROR_LLM_SERVICE_UNAVAILABLE = "STATUS$ERROR_LLM_SERVICE_UNAVAILABLE"
    STATUS_ERROR_LLM_INTERNAL_SERVER_ERROR = "STATUS$ERROR_LLM_INTERNAL_SERVER_ERROR"
    STATUS_ERROR_LLM_OUT_OF_CREDITS = "STATUS$ERROR_LLM_OUT_OF_CREDITS"
    STATUS_ERROR_LLM_CONTENT_POLICY_VIOLATION = "STATUS$ERROR_LLM_CONTENT_POLICY_VIOLATION"
    CHAT_INTERFACE_AGENT_RATE_LIMITED_STOPPED_MESSAGE = "CHAT_INTERFACE$AGENT_RATE_LIMITED_STOPPED_MESSAGE"
    STATUS_GIT_PROVIDER_AUTHENTICATION_ERROR = "STATUS$GIT_PROVIDER_AUTHENTICATION_ERROR"
    STATUS_LLM_RETRY = "STATUS$LLM_RETRY"
    STATUS_ERROR_MEMORY = "STATUS$ERROR_MEMORY"

    def visit(
        self,
        status_stopped: typing.Callable[[], T_Result],
        status_building_runtime: typing.Callable[[], T_Result],
        status_starting_runtime: typing.Callable[[], T_Result],
        status_runtime_started: typing.Callable[[], T_Result],
        status_setting_up_workspace: typing.Callable[[], T_Result],
        status_setting_up_git_hooks: typing.Callable[[], T_Result],
        status_ready: typing.Callable[[], T_Result],
        status_error: typing.Callable[[], T_Result],
        status_error_runtime_disconnected: typing.Callable[[], T_Result],
        status_error_llm_authentication: typing.Callable[[], T_Result],
        status_error_llm_service_unavailable: typing.Callable[[], T_Result],
        status_error_llm_internal_server_error: typing.Callable[[], T_Result],
        status_error_llm_out_of_credits: typing.Callable[[], T_Result],
        status_error_llm_content_policy_violation: typing.Callable[[], T_Result],
        chat_interface_agent_rate_limited_stopped_message: typing.Callable[[], T_Result],
        status_git_provider_authentication_error: typing.Callable[[], T_Result],
        status_llm_retry: typing.Callable[[], T_Result],
        status_error_memory: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RuntimeStatus.STATUS_STOPPED:
            return status_stopped()
        if self is RuntimeStatus.STATUS_BUILDING_RUNTIME:
            return status_building_runtime()
        if self is RuntimeStatus.STATUS_STARTING_RUNTIME:
            return status_starting_runtime()
        if self is RuntimeStatus.STATUS_RUNTIME_STARTED:
            return status_runtime_started()
        if self is RuntimeStatus.STATUS_SETTING_UP_WORKSPACE:
            return status_setting_up_workspace()
        if self is RuntimeStatus.STATUS_SETTING_UP_GIT_HOOKS:
            return status_setting_up_git_hooks()
        if self is RuntimeStatus.STATUS_READY:
            return status_ready()
        if self is RuntimeStatus.STATUS_ERROR:
            return status_error()
        if self is RuntimeStatus.STATUS_ERROR_RUNTIME_DISCONNECTED:
            return status_error_runtime_disconnected()
        if self is RuntimeStatus.STATUS_ERROR_LLM_AUTHENTICATION:
            return status_error_llm_authentication()
        if self is RuntimeStatus.STATUS_ERROR_LLM_SERVICE_UNAVAILABLE:
            return status_error_llm_service_unavailable()
        if self is RuntimeStatus.STATUS_ERROR_LLM_INTERNAL_SERVER_ERROR:
            return status_error_llm_internal_server_error()
        if self is RuntimeStatus.STATUS_ERROR_LLM_OUT_OF_CREDITS:
            return status_error_llm_out_of_credits()
        if self is RuntimeStatus.STATUS_ERROR_LLM_CONTENT_POLICY_VIOLATION:
            return status_error_llm_content_policy_violation()
        if self is RuntimeStatus.CHAT_INTERFACE_AGENT_RATE_LIMITED_STOPPED_MESSAGE:
            return chat_interface_agent_rate_limited_stopped_message()
        if self is RuntimeStatus.STATUS_GIT_PROVIDER_AUTHENTICATION_ERROR:
            return status_git_provider_authentication_error()
        if self is RuntimeStatus.STATUS_LLM_RETRY:
            return status_llm_retry()
        if self is RuntimeStatus.STATUS_ERROR_MEMORY:
            return status_error_memory()
