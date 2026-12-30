

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.life_state_enum import LifeStateEnum
from ..types.paginated_persistent_agent_list_list import PaginatedPersistentAgentListList
from ..types.persistent_agent_detail import PersistentAgentDetail
from ..types.whitelist_policy_enum import WhitelistPolicyEnum
from .raw_client import AsyncRawAgentsApiClient, RawAgentsApiClient


OMIT = typing.cast(typing.Any, ...)


class AgentsApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAgentsApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAgentsApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAgentsApiClient
        """
        return self._raw_client

    def list_persistent_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedPersistentAgentListList:
        """
        Get agents with the Gobii REST API endpoint GET /agents/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPersistentAgentListList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.list_persistent_agents()
        """
        _response = self._raw_client.list_persistent_agents(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def create_persistent_agent(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Create an Agent with the Gobii REST API endpoint POST /agents/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.create_persistent_agent(
            name="name",
        )
        """
        _response = self._raw_client.create_persistent_agent(
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    def get_persistent_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        Get Agent with the Gobii REST API endpoint GET /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.get_persistent_agent(
            id="id",
        )
        """
        _response = self._raw_client.get_persistent_agent(id, request_options=request_options)
        return _response.data

    def update_persistent_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Replace Persistent Agent with the Gobii REST API endpoint PUT /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.update_persistent_agent(
            id_="id",
            name="name",
        )
        """
        _response = self._raw_client.update_persistent_agent(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    def delete_persistent_agent(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Agent with the Gobii REST API endpoint DELETE /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.delete_persistent_agent(
            id="id",
        )
        """
        _response = self._raw_client.delete_persistent_agent(id, request_options=request_options)
        return _response.data

    def partial_update_persistent_agent(
        self,
        id_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Patch Persistent Agent with the Gobii REST API endpoint PATCH /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_path_param : str
            Unique identifier for the agent.

        name : typing.Optional[str]
            Human-readable name for this agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.partial_update_persistent_agent(
            id_path_param="id",
        )
        """
        _response = self._raw_client.partial_update_persistent_agent(
            id_path_param,
            name=name,
            charter=charter,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            request_options=request_options,
        )
        return _response.data

    def activate_persistent_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Activate Agent with the Gobii REST API endpoint POST /agents/{id}/activate/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.activate_persistent_agent(
            id_="id",
            name="name",
        )
        """
        _response = self._raw_client.activate_persistent_agent(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    def deactivate_persistent_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Deactivate Agent with the Gobii REST API endpoint POST /agents/{id}/deactivate/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.deactivate_persistent_agent(
            id_="id",
            name="name",
        )
        """
        _response = self._raw_client.deactivate_persistent_agent(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    def send_persistent_agent_message(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Send a message to an agent. Messages can provide additional information, make requests, and so forth to an agent just as you would communicate with an agent outside of the API.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.send_persistent_agent_message(
            id_="id",
            name="name",
        )
        """
        _response = self._raw_client.send_persistent_agent_message(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    def get_persistent_agent_processing_status(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        Get Agent Processing Status with the Gobii REST API endpoint GET /agents/{id}/processing-status/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.get_persistent_agent_processing_status(
            id="id",
        )
        """
        _response = self._raw_client.get_persistent_agent_processing_status(id, request_options=request_options)
        return _response.data

    def preview_persistent_agent_schedule(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Preview Agent Schedule with the Gobii REST API endpoint POST /agents/{id}/schedule/preview/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.preview_persistent_agent_schedule(
            id_="id",
            name="name",
        )
        """
        _response = self._raw_client.preview_persistent_agent_schedule(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    def get_persistent_agent_timeline(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        Get Agent Timeline with the Gobii REST API endpoint GET /agents/{id}/timeline/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.get_persistent_agent_timeline(
            id="id",
        )
        """
        _response = self._raw_client.get_persistent_agent_timeline(id, request_options=request_options)
        return _response.data

    def list_web_tasks(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        List Web Tasks with the Gobii REST API endpoint GET /agents/{id}/web-tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.agents_api.list_web_tasks(
            id="id",
        )
        """
        _response = self._raw_client.list_web_tasks(id, request_options=request_options)
        return _response.data


class AsyncAgentsApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAgentsApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAgentsApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAgentsApiClient
        """
        return self._raw_client

    async def list_persistent_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedPersistentAgentListList:
        """
        Get agents with the Gobii REST API endpoint GET /agents/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPersistentAgentListList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.list_persistent_agents()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_persistent_agents(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def create_persistent_agent(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Create an Agent with the Gobii REST API endpoint POST /agents/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.create_persistent_agent(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_persistent_agent(
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    async def get_persistent_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        Get Agent with the Gobii REST API endpoint GET /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.get_persistent_agent(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_persistent_agent(id, request_options=request_options)
        return _response.data

    async def update_persistent_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Replace Persistent Agent with the Gobii REST API endpoint PUT /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.update_persistent_agent(
                id_="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_persistent_agent(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    async def delete_persistent_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Agent with the Gobii REST API endpoint DELETE /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.delete_persistent_agent(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_persistent_agent(id, request_options=request_options)
        return _response.data

    async def partial_update_persistent_agent(
        self,
        id_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Patch Persistent Agent with the Gobii REST API endpoint PATCH /agents/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_path_param : str
            Unique identifier for the agent.

        name : typing.Optional[str]
            Human-readable name for this agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.partial_update_persistent_agent(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.partial_update_persistent_agent(
            id_path_param,
            name=name,
            charter=charter,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            request_options=request_options,
        )
        return _response.data

    async def activate_persistent_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Activate Agent with the Gobii REST API endpoint POST /agents/{id}/activate/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.activate_persistent_agent(
                id_="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.activate_persistent_agent(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    async def deactivate_persistent_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Deactivate Agent with the Gobii REST API endpoint POST /agents/{id}/deactivate/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.deactivate_persistent_agent(
                id_="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deactivate_persistent_agent(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    async def send_persistent_agent_message(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Send a message to an agent. Messages can provide additional information, make requests, and so forth to an agent just as you would communicate with an agent outside of the API.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.send_persistent_agent_message(
                id_="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_persistent_agent_message(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    async def get_persistent_agent_processing_status(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        Get Agent Processing Status with the Gobii REST API endpoint GET /agents/{id}/processing-status/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.get_persistent_agent_processing_status(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_persistent_agent_processing_status(id, request_options=request_options)
        return _response.data

    async def preview_persistent_agent_schedule(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        charter: typing.Optional[str] = OMIT,
        short_description: typing.Optional[str] = OMIT,
        schedule: typing.Optional[str] = OMIT,
        schedule_snapshot: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        life_state: typing.Optional[LifeStateEnum] = OMIT,
        whitelist_policy: typing.Optional[WhitelistPolicyEnum] = OMIT,
        last_interaction_at: typing.Optional[dt.datetime] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        browser_use_agent_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint_id: typing.Optional[str] = OMIT,
        preferred_contact_endpoint: typing.Optional[str] = OMIT,
        proactive_opt_in: typing.Optional[bool] = OMIT,
        proactive_last_trigger_at: typing.Optional[dt.datetime] = OMIT,
        template_code: typing.Optional[str] = OMIT,
        enabled_personal_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        available_mcp_servers: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        personal_mcp_server_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PersistentAgentDetail:
        """
        Preview Agent Schedule with the Gobii REST API endpoint POST /agents/{id}/schedule/preview/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            Unique identifier for the agent.

        name : str
            Human-readable name for this agent.

        id : typing.Optional[str]
            ID of the persistent agent.

        charter : typing.Optional[str]
            The assigned objectives of the agent.

        short_description : typing.Optional[str]
            Generated short summary of the agent charter for listings.

        schedule : typing.Optional[str]
            Cron-like schedule expression or interval (e.g., '@daily', '@every 30m').

        schedule_snapshot : typing.Optional[str]
            Snapshot of cron schedule for restoration.

        is_active : typing.Optional[bool]
            Whether this agent is currently active

        life_state : typing.Optional[LifeStateEnum]
            Lifecycle state for soft-expiration. 'paused' is represented by is_active=False.

            * `active` - Active
            * `expired` - Expired

        whitelist_policy : typing.Optional[WhitelistPolicyEnum]
            Controls who can message this agent and who the agent may contact. Manual: only addresses/numbers listed on the agent's allowlist (includes owner/org members by default).

            * `default` - Default (Owner or Org Members)
            * `manual` - Allowed Contacts List

        last_interaction_at : typing.Optional[dt.datetime]
            Timestamp of the last user interaction (reply, edit, etc.).

        created_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was created.

        updated_at : typing.Optional[dt.datetime]
            Timestamp of when this agent was last updated.

        user_id : typing.Optional[int]
            ID of the user that owns the agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        browser_use_agent_id : typing.Optional[str]
            ID of the browser-use agent used by the agent.

        preferred_contact_endpoint_id : typing.Optional[str]
            ID of the preferred contact endpoint used by the agent.

        preferred_contact_endpoint : typing.Optional[str]
            Preferred contact endpoint to use for the agent. Must be either 'email' or 'sms' or a valid endpoint id.

        proactive_opt_in : typing.Optional[bool]
            Enable Gobii to proactively start conversations offering related help for this agent.

        proactive_last_trigger_at : typing.Optional[dt.datetime]
            Timestamp of the most recent proactive outreach trigger.

        template_code : typing.Optional[str]

        enabled_personal_server_ids : typing.Optional[typing.Sequence[str]]
            List of enabled MCP servers to use for the agent.

        available_mcp_servers : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        personal_mcp_server_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.preview_persistent_agent_schedule(
                id_="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_persistent_agent_schedule(
            id_,
            name=name,
            id=id,
            charter=charter,
            short_description=short_description,
            schedule=schedule,
            schedule_snapshot=schedule_snapshot,
            is_active=is_active,
            life_state=life_state,
            whitelist_policy=whitelist_policy,
            last_interaction_at=last_interaction_at,
            created_at=created_at,
            updated_at=updated_at,
            user_id=user_id,
            organization_id=organization_id,
            browser_use_agent_id=browser_use_agent_id,
            preferred_contact_endpoint_id=preferred_contact_endpoint_id,
            preferred_contact_endpoint=preferred_contact_endpoint,
            proactive_opt_in=proactive_opt_in,
            proactive_last_trigger_at=proactive_last_trigger_at,
            template_code=template_code,
            enabled_personal_server_ids=enabled_personal_server_ids,
            available_mcp_servers=available_mcp_servers,
            personal_mcp_server_ids=personal_mcp_server_ids,
            request_options=request_options,
        )
        return _response.data

    async def get_persistent_agent_timeline(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        Get Agent Timeline with the Gobii REST API endpoint GET /agents/{id}/timeline/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.get_persistent_agent_timeline(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_persistent_agent_timeline(id, request_options=request_options)
        return _response.data

    async def list_web_tasks(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PersistentAgentDetail:
        """
        List Web Tasks with the Gobii REST API endpoint GET /agents/{id}/web-tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            Unique identifier for the agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersistentAgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents_api.list_web_tasks(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_web_tasks(id, request_options=request_options)
        return _response.data
