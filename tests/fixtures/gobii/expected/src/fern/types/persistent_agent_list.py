

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .life_state_enum import LifeStateEnum
from .whitelist_policy_enum import WhitelistPolicyEnum


class PersistentAgentList(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the persistent agent.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable name for this agent.
    """

    charter: typing.Optional[str] = pydantic.Field(default=None)
    """
    The assigned objectives of the agent.
    """

    schedule: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').
    """

    is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this agent is currently active
    """

    life_state: typing.Optional[LifeStateEnum] = pydantic.Field(default=None)
    """
    Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.
    
    * `active` - Active
    * `expired` - Expired
    """

    whitelist_policy: typing.Optional[WhitelistPolicyEnum] = pydantic.Field(default=None)
    """
    Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).
    
    * `default` - Default (Owner or Org Members)
    * `manual` - Allowed Contacts List
    """

    last_interaction_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of the last user interaction (reply, edit, etc.).
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when this agent was created.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when this agent was last updated.
    """

    user_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the user that owns the agent.
    """

    organization_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the organization that owns the agent, if any.
    """

    browser_use_agent_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the browser-use agent used by the agent.
    """

    preferred_contact_endpoint_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the preferred contact endpoint used by the agent.
    """

    proactive_opt_in: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable Gobii to proactively start conversations offering related help for this agent.
    """

    proactive_last_trigger_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of the most recent proactive outreach trigger.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
