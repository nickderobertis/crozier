

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mcp_config import McpConfig
from .user_secrets_output import UserSecretsOutput


class GetSettingsModel(UniversalBaseModel):
    """
    Settings with additional token data for the frontend
    """

    language: typing.Optional[str] = None
    agent: typing.Optional[str] = None
    max_iterations: typing.Optional[int] = None
    security_analyzer: typing.Optional[str] = None
    confirmation_mode: typing.Optional[bool] = None
    llm_model: typing.Optional[str] = None
    llm_api_key: typing.Optional[str] = None
    llm_base_url: typing.Optional[str] = None
    remote_runtime_resource_factor: typing.Optional[int] = None
    secrets_store: typing.Optional[UserSecretsOutput] = None
    enable_default_condenser: typing.Optional[bool] = None
    enable_sound_notifications: typing.Optional[bool] = None
    enable_proactive_conversation_starters: typing.Optional[bool] = None
    enable_solvability_analysis: typing.Optional[bool] = None
    user_consents_to_analytics: typing.Optional[bool] = None
    sandbox_base_container_image: typing.Optional[str] = None
    sandbox_runtime_container_image: typing.Optional[str] = None
    mcp_config: typing.Optional[McpConfig] = None
    search_api_key: typing.Optional[str] = None
    sandbox_api_key: typing.Optional[str] = None
    max_budget_per_task: typing.Optional[float] = None
    email: typing.Optional[str] = None
    email_verified: typing.Optional[bool] = None
    git_user_name: typing.Optional[str] = None
    git_user_email: typing.Optional[str] = None
    provider_tokens_set: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    llm_api_key_set: bool
    search_api_key_set: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
