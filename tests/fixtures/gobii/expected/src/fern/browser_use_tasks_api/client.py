

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.agent_detail import AgentDetail
from ..types.cancel_task_response import CancelTaskResponse
from ..types.paginated_agent_list_list import PaginatedAgentListList
from ..types.paginated_task_list_list import PaginatedTaskListList
from ..types.status_enum import StatusEnum
from ..types.task_detail import TaskDetail
from ..types.task_list import TaskList
from .raw_client import AsyncRawBrowserUseTasksApiClient, RawBrowserUseTasksApiClient


OMIT = typing.cast(typing.Any, ...)


class BrowserUseTasksApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBrowserUseTasksApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBrowserUseTasksApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBrowserUseTasksApiClient
        """
        return self._raw_client

    def list_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAgentListList:
        """
        List Legacy Browser-Use Agents with the Gobii REST API endpoint GET /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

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
        PaginatedAgentListList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.list_agents()
        """
        _response = self._raw_client.list_agents(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    def create_agent(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentDetail:
        """
        Create Legacy Browser-Use Agent with the Gobii REST API endpoint POST /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.create_agent(
            name="name",
        )
        """
        _response = self._raw_client.create_agent(
            name=name,
            id=id,
            user_email=user_email,
            created_at=created_at,
            updated_at=updated_at,
            listing_description=listing_description,
            mini_description=mini_description,
            request_options=request_options,
        )
        return _response.data

    def list_tasks(
        self,
        agent_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedTaskListList:
        """
        List Legacy Agent Tasks with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedTaskListList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.list_tasks(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.list_tasks(
            agent_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def assign_task(
        self,
        agent_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Create Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.assign_task(
            agent_id_="agentId",
        )
        """
        _response = self._raw_client.assign_task(
            agent_id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    def get_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskDetail:
        """
        Get Legacy Agent Task with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.get_task(
            agent_id="agentId",
            id="id",
        )
        """
        _response = self._raw_client.get_task(agent_id, id, request_options=request_options)
        return _response.data

    def update_task(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Replace Legacy Agent Task with the Gobii REST API endpoint PUT /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.update_task(
            agent_id_="agentId",
            id_="id",
        )
        """
        _response = self._raw_client.update_task(
            agent_id_,
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    def delete_task(self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Legacy Agent Task with the Gobii REST API endpoint DELETE /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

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
        client.browser_use_tasks_api.delete_task(
            agent_id="agentId",
            id="id",
        )
        """
        _response = self._raw_client.delete_task(agent_id, id, request_options=request_options)
        return _response.data

    def update_task_status_partial(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Patch Legacy Agent Task with the Gobii REST API endpoint PATCH /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.update_task_status_partial(
            agent_id_="agentId",
            id_="id",
        )
        """
        _response = self._raw_client.update_task_status_partial(
            agent_id_,
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    def cancel_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelTaskResponse:
        """
        Cancel Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelTaskResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.cancel_task(
            agent_id="agentId",
            id="id",
        )
        """
        _response = self._raw_client.cancel_task(agent_id, id, request_options=request_options)
        return _response.data

    def get_task_result(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskDetail:
        """
        Get Legacy Agent Task Result with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.get_task_result(
            agent_id="agentId",
            id="id",
        )
        """
        _response = self._raw_client.get_task_result(agent_id, id, request_options=request_options)
        return _response.data

    def get_agent(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AgentDetail:
        """
        Get Legacy Browser-Use Agent with the Gobii REST API endpoint GET /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.get_agent(
            id="id",
        )
        """
        _response = self._raw_client.get_agent(id, request_options=request_options)
        return _response.data

    def update_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentDetail:
        """
        Replace Legacy Browser-Use Agent with the Gobii REST API endpoint PUT /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            A UUID string identifying this browser use agent.

        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.update_agent(
            id_="id",
            name="name",
        )
        """
        _response = self._raw_client.update_agent(
            id_,
            name=name,
            id=id,
            user_email=user_email,
            created_at=created_at,
            updated_at=updated_at,
            listing_description=listing_description,
            mini_description=mini_description,
            request_options=request_options,
        )
        return _response.data

    def delete_agent(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Legacy Browser-Use Agent with the Gobii REST API endpoint DELETE /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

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
        client.browser_use_tasks_api.delete_agent(
            id="id",
        )
        """
        _response = self._raw_client.delete_agent(id, request_options=request_options)
        return _response.data

    def update_agent_status_partial(
        self,
        id_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentDetail:
        """
        Patch Legacy Browser-Use Agent with the Gobii REST API endpoint PATCH /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this browser use agent.

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.update_agent_status_partial(
            id_path_param="id",
        )
        """
        _response = self._raw_client.update_agent_status_partial(
            id_path_param, name=name, request_options=request_options
        )
        return _response.data

    def list_all_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> TaskList:
        """
        List Standalone Legacy Tasks with the Gobii REST API endpoint GET /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.list_all_tasks()
        """
        _response = self._raw_client.list_all_tasks(request_options=request_options)
        return _response.data

    def assign_task2(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Create Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.assign_task2()
        """
        _response = self._raw_client.assign_task2(
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    def get_task2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskDetail:
        """
        Get Standalone Legacy Task with the Gobii REST API endpoint GET /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.get_task2(
            id="id",
        )
        """
        _response = self._raw_client.get_task2(id, request_options=request_options)
        return _response.data

    def update_task2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Replace Standalone Legacy Task with the Gobii REST API endpoint PUT /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.update_task2(
            id_="id",
        )
        """
        _response = self._raw_client.update_task2(
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    def delete_task2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Standalone Legacy Task with the Gobii REST API endpoint DELETE /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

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
        client.browser_use_tasks_api.delete_task2(
            id="id",
        )
        """
        _response = self._raw_client.delete_task2(id, request_options=request_options)
        return _response.data

    def update_task_status_partial2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Patch Standalone Legacy Task with the Gobii REST API endpoint PATCH /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.update_task_status_partial2(
            id_="id",
        )
        """
        _response = self._raw_client.update_task_status_partial2(
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    def cancel_task2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CancelTaskResponse:
        """
        Cancel Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelTaskResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.cancel_task2(
            id="id",
        )
        """
        _response = self._raw_client.cancel_task2(id, request_options=request_options)
        return _response.data

    def get_task_result2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskDetail:
        """
        Get Standalone Legacy Task Result with the Gobii REST API endpoint GET /tasks/browser-use/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )
        client.browser_use_tasks_api.get_task_result2(
            id="id",
        )
        """
        _response = self._raw_client.get_task_result2(id, request_options=request_options)
        return _response.data


class AsyncBrowserUseTasksApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBrowserUseTasksApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBrowserUseTasksApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBrowserUseTasksApiClient
        """
        return self._raw_client

    async def list_agents(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAgentListList:
        """
        List Legacy Browser-Use Agents with the Gobii REST API endpoint GET /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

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
        PaginatedAgentListList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.list_agents()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_agents(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    async def create_agent(
        self,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentDetail:
        """
        Create Legacy Browser-Use Agent with the Gobii REST API endpoint POST /agents/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.create_agent(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_agent(
            name=name,
            id=id,
            user_email=user_email,
            created_at=created_at,
            updated_at=updated_at,
            listing_description=listing_description,
            mini_description=mini_description,
            request_options=request_options,
        )
        return _response.data

    async def list_tasks(
        self,
        agent_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedTaskListList:
        """
        List Legacy Agent Tasks with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedTaskListList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.list_tasks(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tasks(
            agent_id, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def assign_task(
        self,
        agent_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Create Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.assign_task(
                agent_id_="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assign_task(
            agent_id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    async def get_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskDetail:
        """
        Get Legacy Agent Task with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.get_task(
                agent_id="agentId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task(agent_id, id, request_options=request_options)
        return _response.data

    async def update_task(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Replace Legacy Agent Task with the Gobii REST API endpoint PUT /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.update_task(
                agent_id_="agentId",
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_task(
            agent_id_,
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    async def delete_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Legacy Agent Task with the Gobii REST API endpoint DELETE /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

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
            await client.browser_use_tasks_api.delete_task(
                agent_id="agentId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_task(agent_id, id, request_options=request_options)
        return _response.data

    async def update_task_status_partial(
        self,
        agent_id_: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Patch Legacy Agent Task with the Gobii REST API endpoint PATCH /agents/browser-use/{agentId}/tasks/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id_ : str

        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.update_task_status_partial(
                agent_id_="agentId",
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_task_status_partial(
            agent_id_,
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    async def cancel_task(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelTaskResponse:
        """
        Cancel Legacy Agent Task with the Gobii REST API endpoint POST /agents/browser-use/{agentId}/tasks/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelTaskResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.cancel_task(
                agent_id="agentId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_task(agent_id, id, request_options=request_options)
        return _response.data

    async def get_task_result(
        self, agent_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskDetail:
        """
        Get Legacy Agent Task Result with the Gobii REST API endpoint GET /agents/browser-use/{agentId}/tasks/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        agent_id : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.get_task_result(
                agent_id="agentId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_result(agent_id, id, request_options=request_options)
        return _response.data

    async def get_agent(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AgentDetail:
        """
        Get Legacy Browser-Use Agent with the Gobii REST API endpoint GET /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.get_agent(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_agent(id, request_options=request_options)
        return _response.data

    async def update_agent(
        self,
        id_: str,
        *,
        name: str,
        id: typing.Optional[str] = OMIT,
        user_email: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        listing_description: typing.Optional[str] = OMIT,
        mini_description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentDetail:
        """
        Replace Legacy Browser-Use Agent with the Gobii REST API endpoint PUT /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str
            A UUID string identifying this browser use agent.

        name : str

        id : typing.Optional[str]

        user_email : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        listing_description : typing.Optional[str]
            Human-readable description of what the agent does.

        mini_description : typing.Optional[str]
            Human-readable brief description of what the agent does.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.update_agent(
                id_="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_agent(
            id_,
            name=name,
            id=id,
            user_email=user_email,
            created_at=created_at,
            updated_at=updated_at,
            listing_description=listing_description,
            mini_description=mini_description,
            request_options=request_options,
        )
        return _response.data

    async def delete_agent(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Legacy Browser-Use Agent with the Gobii REST API endpoint DELETE /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str
            A UUID string identifying this browser use agent.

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
            await client.browser_use_tasks_api.delete_agent(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_agent(id, request_options=request_options)
        return _response.data

    async def update_agent_status_partial(
        self,
        id_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentDetail:
        """
        Patch Legacy Browser-Use Agent with the Gobii REST API endpoint PATCH /agents/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this browser use agent.

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.update_agent_status_partial(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_agent_status_partial(
            id_path_param, name=name, request_options=request_options
        )
        return _response.data

    async def list_all_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> TaskList:
        """
        List Standalone Legacy Tasks with the Gobii REST API endpoint GET /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.list_all_tasks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_tasks(request_options=request_options)
        return _response.data

    async def assign_task2(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Create Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.assign_task2()


        asyncio.run(main())
        """
        _response = await self._raw_client.assign_task2(
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    async def get_task2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskDetail:
        """
        Get Standalone Legacy Task with the Gobii REST API endpoint GET /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.get_task2(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task2(id, request_options=request_options)
        return _response.data

    async def update_task2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Replace Standalone Legacy Task with the Gobii REST API endpoint PUT /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.update_task2(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_task2(
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    async def delete_task2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Standalone Legacy Task with the Gobii REST API endpoint DELETE /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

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
            await client.browser_use_tasks_api.delete_task2(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_task2(id, request_options=request_options)
        return _response.data

    async def update_task_status_partial2(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        output_schema: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[StatusEnum] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        wait: typing.Optional[int] = OMIT,
        secrets: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credits_cost: typing.Optional[str] = OMIT,
        webhook: typing.Optional[str] = OMIT,
        webhook_last_called_at: typing.Optional[dt.datetime] = OMIT,
        webhook_last_status_code: typing.Optional[int] = OMIT,
        webhook_last_error: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskDetail:
        """
        Patch Standalone Legacy Task with the Gobii REST API endpoint PATCH /tasks/browser-use/{id}/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        agent : typing.Optional[str]

        agent_id : typing.Optional[str]
            ID of the browser-use agent to use for this task. If not specified, the task will be created for the authenticated user's agent.

        organization_id : typing.Optional[str]
            ID of the organization that owns the agent, if any.

        prompt : typing.Optional[str]

        output_schema : typing.Optional[typing.Any]
            Optional JSON schema to define structured output from the agent

        status : typing.Optional[StatusEnum]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        error_message : typing.Optional[str]

        wait : typing.Optional[int]
            Number of seconds to wait for the task to complete before returning. Defaults to 0 (no wait). Providing a value will run the task synchronously.

        secrets : typing.Optional[typing.Dict[str, typing.Any]]
            Domain-specific secrets for the task. REQUIRED FORMAT: {'https://example.com': {'x_api_key': 'value', 'x_username': 'user'}}. Each domain can have multiple secrets. Secret keys will be available as placeholders in the prompt for the specified domains.

        credits_cost : typing.Optional[str]
            Number of task credits used during execution.

        webhook : typing.Optional[str]
            HTTP or HTTPS URL invoked when the task finishes.

        webhook_last_called_at : typing.Optional[dt.datetime]
            Timestamp of the last webhook invocation, if any.

        webhook_last_status_code : typing.Optional[int]
            HTTP status code of the last webhook invocation, if any.

        webhook_last_error : typing.Optional[str]
            Error message of the last webhook invocation, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.update_task_status_partial2(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_task_status_partial2(
            id_,
            id=id,
            agent=agent,
            agent_id=agent_id,
            organization_id=organization_id,
            prompt=prompt,
            output_schema=output_schema,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_message=error_message,
            wait=wait,
            secrets=secrets,
            credits_cost=credits_cost,
            webhook=webhook,
            webhook_last_called_at=webhook_last_called_at,
            webhook_last_status_code=webhook_last_status_code,
            webhook_last_error=webhook_last_error,
            request_options=request_options,
        )
        return _response.data

    async def cancel_task2(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelTaskResponse:
        """
        Cancel Standalone Legacy Task with the Gobii REST API endpoint POST /tasks/browser-use/{id}/cancel/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelTaskResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.cancel_task2(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_task2(id, request_options=request_options)
        return _response.data

    async def get_task_result2(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskDetail:
        """
        Get Standalone Legacy Task Result with the Gobii REST API endpoint GET /tasks/browser-use/{id}/result/. Includes authentication, parameters, request body, response schema, and examples for persistent agents and legacy browser-use automation tasks.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDetail


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authorization="YOUR_AUTHORIZATION",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.browser_use_tasks_api.get_task_result2(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_result2(id, request_options=request_options)
        return _response.data
