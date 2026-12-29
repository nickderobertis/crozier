

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkbenchRecipeEnvironmentBindingSource(enum.StrEnum):
    LITERAL = "literal"
    INSTRUCTION_PATH = "instruction_path"
    WORKSPACE_PATH = "workspace_path"
    LOGS_PATH = "logs_path"
    AGENT_HOME = "agent_home"
    MODEL_NAME = "model_name"
    MODEL_BASE_URL = "model_base_url"
    MODEL_API_KEY = "model_api_key"

    def visit(
        self,
        literal: typing.Callable[[], T_Result],
        instruction_path: typing.Callable[[], T_Result],
        workspace_path: typing.Callable[[], T_Result],
        logs_path: typing.Callable[[], T_Result],
        agent_home: typing.Callable[[], T_Result],
        model_name: typing.Callable[[], T_Result],
        model_base_url: typing.Callable[[], T_Result],
        model_api_key: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkbenchRecipeEnvironmentBindingSource.LITERAL:
            return literal()
        if self is WorkbenchRecipeEnvironmentBindingSource.INSTRUCTION_PATH:
            return instruction_path()
        if self is WorkbenchRecipeEnvironmentBindingSource.WORKSPACE_PATH:
            return workspace_path()
        if self is WorkbenchRecipeEnvironmentBindingSource.LOGS_PATH:
            return logs_path()
        if self is WorkbenchRecipeEnvironmentBindingSource.AGENT_HOME:
            return agent_home()
        if self is WorkbenchRecipeEnvironmentBindingSource.MODEL_NAME:
            return model_name()
        if self is WorkbenchRecipeEnvironmentBindingSource.MODEL_BASE_URL:
            return model_base_url()
        if self is WorkbenchRecipeEnvironmentBindingSource.MODEL_API_KEY:
            return model_api_key()
