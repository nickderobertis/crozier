

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.life_state_enum import LifeStateEnum
from ..types.paginated_persistent_agent_list_list import PaginatedPersistentAgentListList
from ..types.persistent_agent_detail import PersistentAgentDetail
from ..types.whitelist_policy_enum import WhitelistPolicyEnum
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAgentsApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_persistent_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPersistentAgentListList]:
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
        HttpResponse[PaginatedPersistentAgentListList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "agents/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedPersistentAgentListList,
                    parse_obj_as(
                        type_=PaginatedPersistentAgentListList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            "agents/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_persistent_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_persistent_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_path_param)}/",
            method="PATCH",
            json={
                "name": name,
                "charter": charter,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/activate/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/deactivate/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/messages/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_persistent_agent_processing_status(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/processing-status/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/schedule/preview/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_persistent_agent_timeline(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/timeline/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_web_tasks(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PersistentAgentDetail]:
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
        HttpResponse[PersistentAgentDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/web-tasks/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAgentsApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_persistent_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedPersistentAgentListList]:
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
        AsyncHttpResponse[PaginatedPersistentAgentListList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "agents/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedPersistentAgentListList,
                    parse_obj_as(
                        type_=PaginatedPersistentAgentListList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "agents/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_persistent_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_persistent_agent(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_path_param)}/",
            method="PATCH",
            json={
                "name": name,
                "charter": charter,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/activate/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/deactivate/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/messages/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_persistent_agent_processing_status(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/processing-status/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id_)}/schedule/preview/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "charter": charter,
                "short_description": short_description,
                "schedule": schedule,
                "schedule_snapshot": schedule_snapshot,
                "is_active": is_active,
                "life_state": life_state,
                "whitelist_policy": whitelist_policy,
                "last_interaction_at": last_interaction_at,
                "created_at": created_at,
                "updated_at": updated_at,
                "user_id": user_id,
                "organization_id": organization_id,
                "browser_use_agent_id": browser_use_agent_id,
                "preferred_contact_endpoint_id": preferred_contact_endpoint_id,
                "preferred_contact_endpoint": preferred_contact_endpoint,
                "proactive_opt_in": proactive_opt_in,
                "proactive_last_trigger_at": proactive_last_trigger_at,
                "template_code": template_code,
                "enabled_personal_server_ids": enabled_personal_server_ids,
                "available_mcp_servers": available_mcp_servers,
                "personal_mcp_server_ids": personal_mcp_server_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_persistent_agent_timeline(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/timeline/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_web_tasks(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PersistentAgentDetail]:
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
        AsyncHttpResponse[PersistentAgentDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"agents/{encode_path_param(id)}/web-tasks/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PersistentAgentDetail,
                    parse_obj_as(
                        type_=PersistentAgentDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
