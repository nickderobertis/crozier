

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .config_agent import ConfigAgent
from .config_autoupdate import ConfigAutoupdate
from .config_checkpoint import ConfigCheckpoint
from .config_command_value import ConfigCommandValue
from .config_compaction import ConfigCompaction
from .config_compose import ConfigCompose
from .config_distill import ConfigDistill
from .config_dream import ConfigDream
from .config_enterprise import ConfigEnterprise
from .config_experimental import ConfigExperimental
from .config_formatter import ConfigFormatter
from .config_lsp import ConfigLsp
from .config_mcp_value import ConfigMcpValue
from .config_memory import ConfigMemory
from .config_mode import ConfigMode
from .config_model_groups_value import ConfigModelGroupsValue
from .config_plugin_item import ConfigPluginItem
from .config_retry import ConfigRetry
from .config_share import ConfigShare
from .config_skills import ConfigSkills
from .config_voice import ConfigVoice
from .config_watcher import ConfigWatcher
from .config_workflow import ConfigWorkflow
from .layout_config import LayoutConfig
from .llm_server_config import LlmServerConfig
from .log_level import LogLevel
from .permission_config import PermissionConfig
from .provider_config import ProviderConfig
from .server_config import ServerConfig


class Config(UniversalBaseModel):
    schema_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="$schema"),
        pydantic.Field(alias="$schema", description="JSON schema reference for configuration validation"),
    ] = None
    """
    JSON schema reference for configuration validation
    """

    log_level: typing_extensions.Annotated[
        typing.Optional[LogLevel], FieldMetadata(alias="logLevel"), pydantic.Field(alias="logLevel")
    ] = None
    server: typing.Optional[ServerConfig] = None
    llm_server: typing_extensions.Annotated[
        typing.Optional[LlmServerConfig], FieldMetadata(alias="llmServer"), pydantic.Field(alias="llmServer")
    ] = None
    command: typing.Optional[typing.Dict[str, ConfigCommandValue]] = pydantic.Field(default=None)
    """
    Command configuration, see https://mimo.xiaomi.com/mimocode/commands
    """

    skills: typing.Optional[ConfigSkills] = pydantic.Field(default=None)
    """
    Additional skill folder paths
    """

    compose: typing.Optional[ConfigCompose] = pydantic.Field(default=None)
    """
    Compose mode configuration
    """

    watcher: typing.Optional[ConfigWatcher] = None
    snapshot: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable or disable snapshot tracking. When false, filesystem snapshots are not recorded and undoing or reverting will not undo/redo file changes. Defaults to true.
    """

    plugin: typing.Optional[typing.List[ConfigPluginItem]] = None
    share: typing.Optional[ConfigShare] = pydantic.Field(default=None)
    """
    Control sharing behavior:'manual' allows manual sharing via commands, 'auto' enables automatic sharing, 'disabled' disables all sharing
    """

    autoshare: typing.Optional[bool] = pydantic.Field(default=None)
    """
    @deprecated Use 'share' field instead. Share newly created sessions automatically
    """

    autoupdate: typing.Optional[ConfigAutoupdate] = pydantic.Field(default=None)
    """
    Automatically update to the latest version. Set to true to auto-update, false to disable, or 'notify' to show update notifications
    """

    disabled_providers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Disable providers that are loaded automatically
    """

    enabled_providers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    When set, ONLY these providers will be enabled. All other providers will be ignored
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Model to use in the format of provider/model, eg anthropic/claude-2
    """

    small_model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Small model to use for tasks like title generation in the format of provider/model
    """

    vision_model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Model to use for image/vision subagent tasks in the format of provider/model. If unset, a vision-capable model is chosen automatically (in-house models preferred, then cheapest).
    """

    model_groups: typing.Optional[typing.Dict[str, ConfigModelGroupsValue]] = pydantic.Field(default=None)
    """
    Named model groups (capability tiers, e.g. ultra/standard/lite). Each group has a default model and optional member models. A group name can be used anywhere a provider/model string is accepted.
    """

    default_agent: typing.Optional[str] = pydantic.Field(default=None)
    """
    Default agent to use when none is specified. Must be a primary agent. Falls back to 'build' if not set or if the specified agent is invalid.
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom username to display in conversations instead of system username
    """

    mode: typing.Optional[ConfigMode] = pydantic.Field(default=None)
    """
    @deprecated Use `agent` field instead.
    """

    agent: typing.Optional[ConfigAgent] = pydantic.Field(default=None)
    """
    Agent configuration, see https://mimo.xiaomi.com/mimocode/agents
    """

    provider: typing.Optional[typing.Dict[str, ProviderConfig]] = pydantic.Field(default=None)
    """
    Custom provider configurations and model overrides
    """

    retry: typing.Optional[ConfigRetry] = pydantic.Field(default=None)
    """
    Retry budgets for provider requests, streams, and long-running network recovery
    """

    mcp: typing.Optional[typing.Dict[str, ConfigMcpValue]] = pydantic.Field(default=None)
    """
    MCP (Model Context Protocol) server configurations
    """

    formatter: typing.Optional[ConfigFormatter] = None
    lsp: typing.Optional[ConfigLsp] = None
    instructions: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Additional instruction files or patterns to include
    """

    layout: typing.Optional[LayoutConfig] = None
    permission: typing.Optional[PermissionConfig] = None
    tools: typing.Optional[typing.Dict[str, bool]] = None
    enterprise: typing.Optional[ConfigEnterprise] = None
    compaction: typing.Optional[ConfigCompaction] = None
    checkpoint: typing.Optional[ConfigCheckpoint] = None
    memory: typing.Optional[ConfigMemory] = None
    dream: typing.Optional[ConfigDream] = None
    distill: typing.Optional[ConfigDistill] = None
    voice: typing.Optional[ConfigVoice] = pydantic.Field(default=None)
    """
    Voice input provider and model configuration.
    """

    experimental: typing.Optional[ConfigExperimental] = None
    workflow: typing.Optional[ConfigWorkflow] = pydantic.Field(default=None)
    """
    Dynamic workflow runtime settings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
