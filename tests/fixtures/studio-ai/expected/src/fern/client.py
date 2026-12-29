

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.get_response import GetResponse
from .types.post_request_workflow import PostRequestWorkflow
from .types.post_response import PostResponse

if typing.TYPE_CHECKING:
    from .workflow_execution.client import AsyncWorkflowExecutionClient, WorkflowExecutionClient
    from .workflow_management.client import AsyncWorkflowManagementClient, WorkflowManagementClient

OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._workflow_execution: typing.Optional[WorkflowExecutionClient] = None
        self._workflow_management: typing.Optional[WorkflowManagementClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get(
        self,
        *,
        project_id: typing.Optional[str] = None,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetResponse:
        """


        Parameters
        ----------
        project_id : typing.Optional[str]

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get()
        """
        _response = self._raw_client.get(
            project_id=project_id,
            include_agents=include_agents,
            include_roles=include_roles,
            request_options=request_options,
        )
        return _response.data

    def post(
        self,
        *,
        workflow: PostRequestWorkflow,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        thread_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        force_new_session: typing.Optional[typing.Any] = OMIT,
        path: typing.Optional[typing.Any] = OMIT,
        interactive: typing.Optional[typing.Any] = OMIT,
        capture_area: typing.Optional[typing.Any] = OMIT,
        base64data: typing.Optional[typing.Any] = OMIT,
        width: typing.Optional[typing.Any] = OMIT,
        height: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        start_new_conversation: typing.Optional[typing.Any] = OMIT,
        definition: typing.Optional[typing.Any] = OMIT,
        scope: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostResponse:
        """


        Parameters
        ----------
        workflow : PostRequestWorkflow

        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        thread_id : typing.Optional[str]
            Resume existing workflow

        project_id : typing.Optional[str]
            Project context

        content : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        force_new_session : typing.Optional[typing.Any]

        path : typing.Optional[typing.Any]

        interactive : typing.Optional[typing.Any]

        capture_area : typing.Optional[typing.Any]

        base64data : typing.Optional[typing.Any]

        width : typing.Optional[typing.Any]

        height : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        start_new_conversation : typing.Optional[typing.Any]

        definition : typing.Optional[typing.Any]

        scope : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostResponse
            OK

        Examples
        --------
        from fern import FernApi, WorkflowStep

        client = FernApi()
        client.post(
            workflow=WorkflowStep(),
        )
        """
        _response = self._raw_client.post(
            workflow=workflow,
            id=id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            thread_id=thread_id,
            project_id=project_id,
            content=content,
            agent_id=agent_id,
            project_path=project_path,
            force_new_session=force_new_session,
            path=path,
            interactive=interactive,
            capture_area=capture_area,
            base64data=base64data,
            width=width,
            height=height,
            description=description,
            agents=agents,
            start_new_conversation=start_new_conversation,
            definition=definition,
            scope=scope,
            metadata=metadata,
            steps=steps,
            request_options=request_options,
        )
        return _response.data

    def get_api_agents(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_agents()
        """
        _response = self._raw_client.get_api_agents(request_options=request_options)
        return _response.data

    def post_api_agents(
        self,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_agents()
        """
        _response = self._raw_client.post_api_agents(
            id=id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            request_options=request_options,
        )
        return _response.data

    def get_api_agents_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_api_agents_id(
            id="id",
        )
        """
        _response = self._raw_client.get_api_agents_id(id, request_options=request_options)
        return _response.data

    def put_api_agents_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_agents_id(
            id="id",
        )
        """
        _response = self._raw_client.put_api_agents_id(
            id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            request_options=request_options,
        )
        return _response.data

    def delete_api_agents_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.delete_api_agents_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_agents_id(id, request_options=request_options)
        return _response.data

    def delete_api_agents_session(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_agents_session()
        """
        _response = self._raw_client.delete_api_agents_session(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    def post_api_agents_id_spawn(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_agents_id_spawn(
            id="id",
        )
        """
        _response = self._raw_client.post_api_agents_id_spawn(
            id, project_id=project_id, request_options=request_options
        )
        return _response.data

    def put_api_agents_id_status(
        self,
        id: str,
        *,
        status: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        status : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_agents_id_status(
            id="id",
        )
        """
        _response = self._raw_client.put_api_agents_id_status(id, status=status, request_options=request_options)
        return _response.data

    def post_api_agents_id_abort(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_agents_id_abort(
            id="id",
        )
        """
        _response = self._raw_client.post_api_agents_id_abort(
            id, project_id=project_id, request_options=request_options
        )
        return _response.data

    def post_api_agents_id_clear_session(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        old_session_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        old_session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_agents_id_clear_session(
            id="id",
        )
        """
        _response = self._raw_client.post_api_agents_id_clear_session(
            id, project_id=project_id, old_session_id=old_session_id, request_options=request_options
        )
        return _response.data

    def get_api_agent_roles_agent_id(
        self,
        agent_id: str,
        *,
        project_id: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        project_id : typing.Optional[str]

        role : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_agent_roles_agent_id(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.get_api_agent_roles_agent_id(
            agent_id, project_id=project_id, role=role, request_options=request_options
        )
        return _response.data

    def post_api_agent_roles_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_agent_roles_batch()
        """
        _response = self._raw_client.post_api_agent_roles_batch(request_options=request_options)
        return _response.data

    def get_api_agent_roles_project_project_id(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_agent_roles_project_project_id(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_api_agent_roles_project_project_id(project_id, request_options=request_options)
        return _response.data

    def post_api_agent_roles_batch_assign(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_agent_roles_batch_assign()
        """
        _response = self._raw_client.post_api_agent_roles_batch_assign(request_options=request_options)
        return _response.data

    def put_api_agent_roles_project_id_role(
        self,
        project_id: str,
        role: str,
        *,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        has_custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        has_custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_agent_roles_project_id_role(
            project_id="projectId",
            role="role",
        )
        """
        _response = self._raw_client.put_api_agent_roles_project_id_role(
            project_id,
            role,
            agent_config_id=agent_config_id,
            custom_tools=custom_tools,
            has_custom_tools=has_custom_tools,
            request_options=request_options,
        )
        return _response.data

    def delete_api_agent_roles_project_id_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_agent_roles_project_id_role(
            project_id="projectId",
            role="role",
        )
        """
        _response = self._raw_client.delete_api_agent_roles_project_id_role(
            project_id, role, request_options=request_options
        )
        return _response.data

    def get_api_agent_roles_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_agent_roles_configs()
        """
        _response = self._raw_client.get_api_agent_roles_configs(request_options=request_options)
        return _response.data

    def post_api_agent_roles_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_agent_roles_configs()
        """
        _response = self._raw_client.post_api_agent_roles_configs(request_options=request_options)
        return _response.data

    def put_api_agent_roles_configs_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = FernApi()
        client.put_api_agent_roles_configs_id(
            id="id",
        )
        """
        _response = self._raw_client.put_api_agent_roles_configs_id(id, request_options=request_options)
        return _response.data

    def delete_api_agent_roles_configs_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = FernApi()
        client.delete_api_agent_roles_configs_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_agent_roles_configs_id(id, request_options=request_options)
        return _response.data

    def get_api_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_teams()
        """
        _response = self._raw_client.get_api_teams(request_options=request_options)
        return _response.data

    def post_api_teams(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_teams()
        """
        _response = self._raw_client.post_api_teams(
            name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    def get_api_teams_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_api_teams_id(
            id="id",
        )
        """
        _response = self._raw_client.get_api_teams_id(id, request_options=request_options)
        return _response.data

    def put_api_teams_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_teams_id(
            id="id",
        )
        """
        _response = self._raw_client.put_api_teams_id(
            id, name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    def delete_api_teams_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.delete_api_teams_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_teams_id(id, request_options=request_options)
        return _response.data

    def post_api_teams_id_spawn(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_teams_id_spawn(
            id="id",
        )
        """
        _response = self._raw_client.post_api_teams_id_spawn(id, project_id=project_id, request_options=request_options)
        return _response.data

    def post_api_teams_id_clone(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_teams_id_clone(
            id="id",
        )
        """
        _response = self._raw_client.post_api_teams_id_clone(id, name=name, request_options=request_options)
        return _response.data

    def post_api_teams_import(
        self, *, team: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        team : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_teams_import()
        """
        _response = self._raw_client.post_api_teams_import(team=team, request_options=request_options)
        return _response.data

    def post_api_messages_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_messages_batch()
        """
        _response = self._raw_client.post_api_messages_batch(request_options=request_options)
        return _response.data

    def get_api_messages_batch_batch_id_status(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_messages_batch_batch_id_status(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.get_api_messages_batch_batch_id_status(batch_id, request_options=request_options)
        return _response.data

    def post_api_messages_batch_batch_id_abort(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_messages_batch_batch_id_abort(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.post_api_messages_batch_batch_id_abort(batch_id, request_options=request_options)
        return _response.data

    def post_api_messages(
        self,
        *,
        content: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        force_new_session: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        content : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        force_new_session : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_messages()
        """
        _response = self._raw_client.post_api_messages(
            content=content,
            project_id=project_id,
            agent_id=agent_id,
            project_path=project_path,
            role=role,
            force_new_session=force_new_session,
            request_options=request_options,
        )
        return _response.data

    def post_api_messages_mention(
        self,
        *,
        message: typing.Optional[typing.Any] = OMIT,
        from_agent_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        target_project_id: typing.Optional[typing.Any] = OMIT,
        wait: typing.Optional[typing.Any] = OMIT,
        timeout: typing.Optional[typing.Any] = OMIT,
        format: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        message : typing.Optional[typing.Any]

        from_agent_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        target_project_id : typing.Optional[typing.Any]

        wait : typing.Optional[typing.Any]

        timeout : typing.Optional[typing.Any]

        format : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_messages_mention()
        """
        _response = self._raw_client.post_api_messages_mention(
            message=message,
            from_agent_id=from_agent_id,
            project_id=project_id,
            target_project_id=target_project_id,
            wait=wait,
            timeout=timeout,
            format=format,
            request_options=request_options,
        )
        return _response.data

    def delete_api_messages_sessions_project_id_agent_id(
        self, project_id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_messages_sessions_project_id_agent_id(
            project_id="projectId",
            agent_id="agentId",
        )
        """
        _response = self._raw_client.delete_api_messages_sessions_project_id_agent_id(
            project_id, agent_id, request_options=request_options
        )
        return _response.data

    def post_api_messages_system(
        self,
        *,
        session_id: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_messages_system()
        """
        _response = self._raw_client.post_api_messages_system(
            session_id=session_id, content=content, type=type, request_options=request_options
        )
        return _response.data

    def post_api_messages_abort(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_messages_abort()
        """
        _response = self._raw_client.post_api_messages_abort(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    def get_api_invoke_roles_project_id(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_invoke_roles_project_id(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_api_invoke_roles_project_id(project_id, request_options=request_options)
        return _response.data

    def post_api_invoke_async(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_invoke_async()
        """
        _response = self._raw_client.post_api_invoke_async(request_options=request_options)
        return _response.data

    def get_api_invoke_stream_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_invoke_stream_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.get_api_invoke_stream_thread_id(thread_id, request_options=request_options)
        return _response.data

    def get_api_invoke_status_status_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_invoke_status_status_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.get_api_invoke_status_status_thread_id(thread_id, request_options=request_options)
        return _response.data

    def post_api_invoke_status_status_thread_id(
        self,
        thread_id: str,
        *,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_invoke_status_status_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.post_api_invoke_status_status_thread_id(
            thread_id, steps=steps, request_options=request_options
        )
        return _response.data

    def get_api_invoke_status_workflows(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_invoke_status_workflows()
        """
        _response = self._raw_client.get_api_invoke_status_workflows(request_options=request_options)
        return _response.data

    def delete_api_invoke_status_workflows(
        self,
        *,
        thread_ids: typing.Optional[typing.Any] = OMIT,
        days_old: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_ids : typing.Optional[typing.Any]

        days_old : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_invoke_status_workflows()
        """
        _response = self._raw_client.delete_api_invoke_status_workflows(
            thread_ids=thread_ids, days_old=days_old, request_options=request_options
        )
        return _response.data

    def get_api_invoke_status_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_invoke_status_events()
        """
        _response = self._raw_client.get_api_invoke_status_events(request_options=request_options)
        return _response.data

    def delete_api_invoke_status_workflows_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_invoke_status_workflows_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.delete_api_invoke_status_workflows_thread_id(
            thread_id, request_options=request_options
        )
        return _response.data

    def get_api_workflow_graph_thread_id(
        self,
        thread_id: str,
        *,
        consolidate_loops: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        consolidate_loops : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_workflow_graph_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.get_api_workflow_graph_thread_id(
            thread_id, consolidate_loops=consolidate_loops, request_options=request_options
        )
        return _response.data

    def get_api_operator_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_operator_config()
        """
        _response = self._raw_client.get_api_operator_config(request_options=request_options)
        return _response.data

    def put_api_operator_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_operator_config()
        """
        _response = self._raw_client.put_api_operator_config(request_options=request_options)
        return _response.data

    def post_api_operator_reset(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_operator_reset()
        """
        _response = self._raw_client.post_api_operator_reset(request_options=request_options)
        return _response.data

    def post_api_operator_test(
        self,
        *,
        text: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        text : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_operator_test()
        """
        _response = self._raw_client.post_api_operator_test(text=text, context=context, request_options=request_options)
        return _response.data

    def get_api_system_process_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_system_process_stats()
        """
        _response = self._raw_client.get_api_system_process_stats(request_options=request_options)
        return _response.data

    def get_api_system_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_system_health()
        """
        _response = self._raw_client.get_api_system_health(request_options=request_options)
        return _response.data

    def post_api_system_detect_command(
        self, *, command: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        command : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_system_detect_command()
        """
        _response = self._raw_client.post_api_system_detect_command(command=command, request_options=request_options)
        return _response.data

    def post_api_system_check_path(
        self, *, path: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_system_check_path()
        """
        _response = self._raw_client.post_api_system_check_path(path=path, request_options=request_options)
        return _response.data

    def get_api_settings_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_system()
        """
        _response = self._raw_client.get_api_settings_system(request_options=request_options)
        return _response.data

    def put_api_settings_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_settings_system()
        """
        _response = self._raw_client.put_api_settings_system(request_options=request_options)
        return _response.data

    def get_api_settings_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_hooks()
        """
        _response = self._raw_client.get_api_settings_hooks(project_path=project_path, request_options=request_options)
        return _response.data

    def put_api_settings_hooks(
        self,
        *,
        project_path: typing.Optional[str] = None,
        location: typing.Optional[typing.Any] = OMIT,
        hooks: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        location : typing.Optional[typing.Any]

        hooks : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_settings_hooks()
        """
        _response = self._raw_client.put_api_settings_hooks(
            project_path=project_path, location=location, hooks=hooks, request_options=request_options
        )
        return _response.data

    def get_api_settings_mcp_servers(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_mcp_servers()
        """
        _response = self._raw_client.get_api_settings_mcp_servers(request_options=request_options)
        return _response.data

    def get_api_settings_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_models()
        """
        _response = self._raw_client.get_api_settings_models(request_options=request_options)
        return _response.data

    def get_api_settings_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_teams()
        """
        _response = self._raw_client.get_api_settings_teams(request_options=request_options)
        return _response.data

    def post_api_settings_teams(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_settings_teams()
        """
        _response = self._raw_client.post_api_settings_teams(
            name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    def get_api_settings_playground_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_playground_defaults()
        """
        _response = self._raw_client.get_api_settings_playground_defaults(request_options=request_options)
        return _response.data

    def get_api_settings_playground(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_playground()
        """
        _response = self._raw_client.get_api_settings_playground(request_options=request_options)
        return _response.data

    def put_api_settings_playground(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_settings_playground()
        """
        _response = self._raw_client.put_api_settings_playground(settings=settings, request_options=request_options)
        return _response.data

    def get_api_settings_all_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_all_hooks()
        """
        _response = self._raw_client.get_api_settings_all_hooks(
            project_path=project_path, request_options=request_options
        )
        return _response.data

    def get_api_settings_claude_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_claude_defaults()
        """
        _response = self._raw_client.get_api_settings_claude_defaults(request_options=request_options)
        return _response.data

    def put_api_settings_claude_defaults(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_settings_claude_defaults()
        """
        _response = self._raw_client.put_api_settings_claude_defaults(
            settings=settings, request_options=request_options
        )
        return _response.data

    def get_api_settings_telemetry(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_telemetry()
        """
        _response = self._raw_client.get_api_settings_telemetry(request_options=request_options)
        return _response.data

    def put_api_settings_telemetry(
        self,
        *,
        enable_telemetry: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        enable_telemetry : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_settings_telemetry()
        """
        _response = self._raw_client.put_api_settings_telemetry(
            enable_telemetry=enable_telemetry, request_options=request_options
        )
        return _response.data

    def get_api_settings_claude_instructions(
        self,
        *,
        project_path: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_claude_instructions()
        """
        _response = self._raw_client.get_api_settings_claude_instructions(
            project_path=project_path, scope=scope, request_options=request_options
        )
        return _response.data

    def put_api_settings_claude_instructions(
        self,
        *,
        scope: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        scope : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_settings_claude_instructions()
        """
        _response = self._raw_client.put_api_settings_claude_instructions(
            scope=scope, content=content, project_path=project_path, request_options=request_options
        )
        return _response.data

    def get_api_settings_mcp(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_mcp()
        """
        _response = self._raw_client.get_api_settings_mcp(request_options=request_options)
        return _response.data

    def post_api_settings_mcp_servers(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        command: typing.Optional[typing.Any] = OMIT,
        args: typing.Optional[typing.Any] = OMIT,
        env: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        command : typing.Optional[typing.Any]

        args : typing.Optional[typing.Any]

        env : typing.Optional[typing.Any]

        enabled : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_settings_mcp_servers()
        """
        _response = self._raw_client.post_api_settings_mcp_servers(
            name=name, command=command, args=args, env=env, enabled=enabled, request_options=request_options
        )
        return _response.data

    def put_api_settings_mcp_servers_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_settings_mcp_servers_id(
            id="id",
        )
        """
        _response = self._raw_client.put_api_settings_mcp_servers_id(id, name=name, request_options=request_options)
        return _response.data

    def delete_api_settings_mcp_servers_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = FernApi()
        client.delete_api_settings_mcp_servers_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_settings_mcp_servers_id(id, request_options=request_options)
        return _response.data

    def post_api_settings_mcp_import(
        self,
        *,
        mcp_servers: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        mcp_servers : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_settings_mcp_import()
        """
        _response = self._raw_client.post_api_settings_mcp_import(
            mcp_servers=mcp_servers, request_options=request_options
        )
        return _response.data

    def get_api_settings_mcp_export(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_mcp_export()
        """
        _response = self._raw_client.get_api_settings_mcp_export(request_options=request_options)
        return _response.data

    def get_api_settings_mcp_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_settings_mcp_config()
        """
        _response = self._raw_client.get_api_settings_mcp_config(request_options=request_options)
        return _response.data

    def get_api_mcp_config_generate(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_mcp_config_generate()
        """
        _response = self._raw_client.get_api_mcp_config_generate(request_options=request_options)
        return _response.data

    def get_api_mcp_config_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_mcp_config_tools()
        """
        _response = self._raw_client.get_api_mcp_config_tools(request_options=request_options)
        return _response.data

    def post_api_studio_intelligence_initialize(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_studio_intelligence_initialize()
        """
        _response = self._raw_client.post_api_studio_intelligence_initialize(request_options=request_options)
        return _response.data

    def get_api_studio_intelligence_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_studio_intelligence_status()
        """
        _response = self._raw_client.get_api_studio_intelligence_status(request_options=request_options)
        return _response.data

    def post_api_screenshot(
        self,
        *,
        path: typing.Optional[typing.Any] = OMIT,
        interactive: typing.Optional[typing.Any] = OMIT,
        capture_area: typing.Optional[typing.Any] = OMIT,
        base64data: typing.Optional[typing.Any] = OMIT,
        width: typing.Optional[typing.Any] = OMIT,
        height: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        path : typing.Optional[typing.Any]

        interactive : typing.Optional[typing.Any]

        capture_area : typing.Optional[typing.Any]

        base64data : typing.Optional[typing.Any]

        width : typing.Optional[typing.Any]

        height : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_screenshot()
        """
        _response = self._raw_client.post_api_screenshot(
            path=path,
            interactive=interactive,
            capture_area=capture_area,
            base64data=base64data,
            width=width,
            height=height,
            request_options=request_options,
        )
        return _response.data

    def get_api_ai_capabilities(
        self, *, trigger: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        trigger : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_ai_capabilities()
        """
        _response = self._raw_client.get_api_ai_capabilities(trigger=trigger, request_options=request_options)
        return _response.data

    def post_api_ai_capabilities(
        self,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_ai_capabilities()
        """
        _response = self._raw_client.post_api_ai_capabilities(id=id, name=name, request_options=request_options)
        return _response.data

    def post_api_ai_execute(
        self,
        *,
        capability_id: typing.Optional[typing.Any] = OMIT,
        input: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        capability_id : typing.Optional[typing.Any]

        input : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_ai_execute()
        """
        _response = self._raw_client.post_api_ai_execute(
            capability_id=capability_id, input=input, context=context, request_options=request_options
        )
        return _response.data

    def put_api_ai_capabilities_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_ai_capabilities_id(
            id_path_param="id",
        )
        """
        _response = self._raw_client.put_api_ai_capabilities_id(
            id_path_param, id=id, metadata=metadata, request_options=request_options
        )
        return _response.data

    def delete_api_ai_capabilities_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = FernApi()
        client.delete_api_ai_capabilities_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_ai_capabilities_id(id, request_options=request_options)
        return _response.data

    def get_api_ai_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_ai_models()
        """
        _response = self._raw_client.get_api_ai_models(request_options=request_options)
        return _response.data

    def post_api_ai_cancel(
        self, *, session_id: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_ai_cancel()
        """
        _response = self._raw_client.post_api_ai_cancel(session_id=session_id, request_options=request_options)
        return _response.data

    def get_api_ai_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_ai_status()
        """
        _response = self._raw_client.get_api_ai_status(request_options=request_options)
        return _response.data

    def get_api_ai_conversation_session_id(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_ai_conversation_session_id(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_api_ai_conversation_session_id(session_id, request_options=request_options)
        return _response.data

    def post_api_langchain_execute(
        self,
        *,
        capability_id: typing.Optional[typing.Any] = OMIT,
        input: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        capability_id : typing.Optional[typing.Any]

        input : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_langchain_execute()
        """
        _response = self._raw_client.post_api_langchain_execute(
            capability_id=capability_id, input=input, context=context, request_options=request_options
        )
        return _response.data

    def get_api_langchain_capabilities(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_langchain_capabilities()
        """
        _response = self._raw_client.get_api_langchain_capabilities(request_options=request_options)
        return _response.data

    def get_api_storage_namespaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_storage_namespaces()
        """
        _response = self._raw_client.get_api_storage_namespaces(request_options=request_options)
        return _response.data

    def get_api_storage_items(
        self,
        *,
        namespace: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : typing.Optional[str]

        search : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_storage_items()
        """
        _response = self._raw_client.get_api_storage_items(
            namespace=namespace, search=search, limit=limit, request_options=request_options
        )
        return _response.data

    def get_api_storage_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_storage_item_namespace_key(
            namespace="namespace",
            key="key",
        )
        """
        _response = self._raw_client.get_api_storage_item_namespace_key(namespace, key, request_options=request_options)
        return _response.data

    def post_api_storage_item_namespace_key(
        self,
        namespace: str,
        key: str,
        *,
        value: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        encrypt: typing.Optional[typing.Any] = OMIT,
        ttl: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        value : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        encrypt : typing.Optional[typing.Any]

        ttl : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_storage_item_namespace_key(
            namespace="namespace",
            key="key",
        )
        """
        _response = self._raw_client.post_api_storage_item_namespace_key(
            namespace, key, value=value, type=type, encrypt=encrypt, ttl=ttl, request_options=request_options
        )
        return _response.data

    def delete_api_storage_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_storage_item_namespace_key(
            namespace="namespace",
            key="key",
        )
        """
        _response = self._raw_client.delete_api_storage_item_namespace_key(
            namespace, key, request_options=request_options
        )
        return _response.data

    def get_api_storage_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_storage_stats()
        """
        _response = self._raw_client.get_api_storage_stats(request_options=request_options)
        return _response.data

    def post_api_storage_vacuum(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_storage_vacuum()
        """
        _response = self._raw_client.post_api_storage_vacuum(request_options=request_options)
        return _response.data

    def post_api_storage_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_storage_backup()
        """
        _response = self._raw_client.post_api_storage_backup(request_options=request_options)
        return _response.data

    def get_api_workspace(
        self,
        *,
        project_id: typing.Optional[str] = None,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[str]

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_workspace()
        """
        _response = self._raw_client.get_api_workspace(
            project_id=project_id,
            include_agents=include_agents,
            include_roles=include_roles,
            request_options=request_options,
        )
        return _response.data

    def get_api_workspace_project_id(
        self,
        project_id: str,
        *,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_workspace_project_id(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_api_workspace_project_id(
            project_id, include_agents=include_agents, include_roles=include_roles, request_options=request_options
        )
        return _response.data

    def post_api_workspace_refresh(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_workspace_refresh()
        """
        _response = self._raw_client.post_api_workspace_refresh(request_options=request_options)
        return _response.data

    def get_api_workspace_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_workspace_health()
        """
        _response = self._raw_client.get_api_workspace_health(request_options=request_options)
        return _response.data

    def get_api_session_search_search(
        self,
        *,
        file: typing.Optional[str] = None,
        types: typing.Optional[str] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        file : typing.Optional[str]

        types : typing.Optional[str]

        start_date : typing.Optional[str]

        end_date : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_session_search_search()
        """
        _response = self._raw_client.get_api_session_search_search(
            file=file, types=types, start_date=start_date, end_date=end_date, request_options=request_options
        )
        return _response.data

    def get_api_claude_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_claude_projects()
        """
        _response = self._raw_client.get_api_claude_projects(request_options=request_options)
        return _response.data

    def post_api_claude_launch_launch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_claude_launch_launch()
        """
        _response = self._raw_client.post_api_claude_launch_launch(request_options=request_options)
        return _response.data

    def post_api_claude_launch_test_env(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_claude_launch_test_env()
        """
        _response = self._raw_client.post_api_claude_launch_test_env(request_options=request_options)
        return _response.data

    def get_api_studio_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_studio_projects()
        """
        _response = self._raw_client.get_api_studio_projects(request_options=request_options)
        return _response.data

    def post_api_studio_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_studio_projects()
        """
        _response = self._raw_client.post_api_studio_projects(request_options=request_options)
        return _response.data

    def get_api_studio_projects_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_api_studio_projects_id(
            id="id",
        )
        """
        _response = self._raw_client.get_api_studio_projects_id(id, request_options=request_options)
        return _response.data

    def put_api_studio_projects_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.put_api_studio_projects_id(
            id="id",
        )
        """
        _response = self._raw_client.put_api_studio_projects_id(id, request_options=request_options)
        return _response.data

    def delete_api_studio_projects_id(
        self,
        id: str,
        *,
        delete_workspace: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        delete_workspace : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_studio_projects_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_studio_projects_id(
            id, delete_workspace=delete_workspace, request_options=request_options
        )
        return _response.data

    def post_api_studio_projects_id_agents(
        self,
        id: str,
        *,
        role: typing.Optional[typing.Any] = OMIT,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : typing.Optional[typing.Any]

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_studio_projects_id_agents(
            id="id",
        )
        """
        _response = self._raw_client.post_api_studio_projects_id_agents(
            id, role=role, agent_config_id=agent_config_id, custom_tools=custom_tools, request_options=request_options
        )
        return _response.data

    def delete_api_studio_projects_id_agents_role(
        self, id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_studio_projects_id_agents_role(
            id="id",
            role="role",
        )
        """
        _response = self._raw_client.delete_api_studio_projects_id_agents_role(
            id, role, request_options=request_options
        )
        return _response.data

    def get_api_studio_projects_id_agents_short_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = FernApi()
        client.get_api_studio_projects_id_agents_short_ids(
            id="id",
        )
        """
        _response = self._raw_client.get_api_studio_projects_id_agents_short_ids(id, request_options=request_options)
        return _response.data

    def post_api_studio_projects_id_team_template(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_studio_projects_id_team_template(
            id="id",
        )
        """
        _response = self._raw_client.post_api_studio_projects_id_team_template(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def get_api_studio_projects_id_sessions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = FernApi()
        client.get_api_studio_projects_id_sessions(
            id="id",
        )
        """
        _response = self._raw_client.get_api_studio_projects_id_sessions(id, request_options=request_options)
        return _response.data

    def get_api_studio_projects_id_agents_agent_id_session(
        self, id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_studio_projects_id_agents_agent_id_session(
            id="id",
            agent_id="agentId",
        )
        """
        _response = self._raw_client.get_api_studio_projects_id_agents_agent_id_session(
            id, agent_id, request_options=request_options
        )
        return _response.data

    def get_api_studio_projects_id_sessions_session_id_messages(
        self,
        id: str,
        session_id: str,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_studio_projects_id_sessions_session_id_messages(
            id="id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_api_studio_projects_id_sessions_session_id_messages(
            id, session_id, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    def delete_api_studio_projects_id_sessions_session_id(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_studio_projects_id_sessions_session_id(
            id="id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.delete_api_studio_projects_id_sessions_session_id(
            id, session_id, request_options=request_options
        )
        return _response.data

    def get_api_studio_projects_id_sessions_session_id_export(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_studio_projects_id_sessions_session_id_export(
            id="id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_api_studio_projects_id_sessions_session_id_export(
            id, session_id, request_options=request_options
        )
        return _response.data

    def get_api_tool_permissions_presets(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_tool_permissions_presets()
        """
        _response = self._raw_client.get_api_tool_permissions_presets(request_options=request_options)
        return _response.data

    def get_api_tool_permissions_agents_agent_id(
        self, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_tool_permissions_agents_agent_id(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.get_api_tool_permissions_agents_agent_id(agent_id, request_options=request_options)
        return _response.data

    def put_api_tool_permissions_agents_agent_id(
        self,
        agent_id: str,
        *,
        permissions: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        permissions : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_api_tool_permissions_agents_agent_id(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.put_api_tool_permissions_agents_agent_id(
            agent_id, permissions=permissions, request_options=request_options
        )
        return _response.data

    def post_api_tool_permissions_agents_agent_id_preset(
        self,
        agent_id: str,
        *,
        preset_name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        preset_name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_tool_permissions_agents_agent_id_preset(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.post_api_tool_permissions_agents_agent_id_preset(
            agent_id, preset_name=preset_name, request_options=request_options
        )
        return _response.data

    def get_api_tool_permissions_projects_project_id_agents_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_tool_permissions_projects_project_id_agents_role(
            project_id="projectId",
            role="role",
        )
        """
        _response = self._raw_client.get_api_tool_permissions_projects_project_id_agents_role(
            project_id, role, request_options=request_options
        )
        return _response.data

    def post_api_tool_permissions_validate(
        self,
        *,
        tool_name: typing.Optional[typing.Any] = OMIT,
        args: typing.Optional[typing.Any] = OMIT,
        permissions: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        tool_name : typing.Optional[typing.Any]

        args : typing.Optional[typing.Any]

        permissions : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_tool_permissions_validate()
        """
        _response = self._raw_client.post_api_tool_permissions_validate(
            tool_name=tool_name, args=args, permissions=permissions, request_options=request_options
        )
        return _response.data

    def get_api_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_tools()
        """
        _response = self._raw_client.get_api_tools(request_options=request_options)
        return _response.data

    def get_api_tools_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_tools_permissions()
        """
        _response = self._raw_client.get_api_tools_permissions(request_options=request_options)
        return _response.data

    def get_api_tools_check_tool_name(
        self, tool_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tool_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_tools_check_tool_name(
            tool_name="toolName",
        )
        """
        _response = self._raw_client.get_api_tools_check_tool_name(tool_name, request_options=request_options)
        return _response.data

    def post_api_workflows_validate(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_workflows_validate()
        """
        _response = self._raw_client.post_api_workflows_validate(
            name=name, metadata=metadata, steps=steps, request_options=request_options
        )
        return _response.data

    def post_api_workflows_execute(
        self,
        *,
        workflow: typing.Optional[typing.Any] = OMIT,
        thread_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        start_new_conversation: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        workflow : typing.Optional[typing.Any]

        thread_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        start_new_conversation : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_workflows_execute()
        """
        _response = self._raw_client.post_api_workflows_execute(
            workflow=workflow,
            thread_id=thread_id,
            project_id=project_id,
            start_new_conversation=start_new_conversation,
            request_options=request_options,
        )
        return _response.data

    def get_api_workflows_saved_search(
        self, *, tags: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tags : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_workflows_saved_search()
        """
        _response = self._raw_client.get_api_workflows_saved_search(tags=tags, request_options=request_options)
        return _response.data

    def get_api_workflows_saved_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_workflows_saved_health()
        """
        _response = self._raw_client.get_api_workflows_saved_health(request_options=request_options)
        return _response.data

    def post_api_workflows_saved(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        definition: typing.Optional[typing.Any] = OMIT,
        scope: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        definition : typing.Optional[typing.Any]

        scope : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_workflows_saved()
        """
        _response = self._raw_client.post_api_workflows_saved(
            name=name, definition=definition, scope=scope, project_id=project_id, request_options=request_options
        )
        return _response.data

    def get_api_workflows_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_api_workflows_saved_id(
            id="id",
        )
        """
        _response = self._raw_client.get_api_workflows_saved_id(id, request_options=request_options)
        return _response.data

    def put_api_workflows_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.put_api_workflows_saved_id(
            id="id",
        )
        """
        _response = self._raw_client.put_api_workflows_saved_id(id, request_options=request_options)
        return _response.data

    def delete_api_workflows_saved_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = FernApi()
        client.delete_api_workflows_saved_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_workflows_saved_id(id, request_options=request_options)
        return _response.data

    def post_api_workflows_saved_bulk(
        self, *, workflows: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        workflows : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_api_workflows_saved_bulk()
        """
        _response = self._raw_client.post_api_workflows_saved_bulk(workflows=workflows, request_options=request_options)
        return _response.data

    def delete_api_workflows_saved_bulk(
        self, *, ids: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_api_workflows_saved_bulk()
        """
        _response = self._raw_client.delete_api_workflows_saved_bulk(ids=ids, request_options=request_options)
        return _response.data

    def get_api_health_checkpointer(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_health_checkpointer()
        """
        _response = self._raw_client.get_api_health_checkpointer(request_options=request_options)
        return _response.data

    def get_api_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_health()
        """
        _response = self._raw_client.get_api_health(request_options=request_options)
        return _response.data

    def get_api_api_docs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_api_docs()
        """
        _response = self._raw_client.get_api_api_docs(request_options=request_options)
        return _response.data

    def get_api_api_docs_json(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_api_docs_json()
        """
        _response = self._raw_client.get_api_api_docs_json(request_options=request_options)
        return _response.data

    def get_api_api_docs_swagger(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_api_docs_swagger()
        """
        _response = self._raw_client.get_api_api_docs_swagger(request_options=request_options)
        return _response.data

    def get_api_api_docs_redoc(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_api_docs_redoc()
        """
        _response = self._raw_client.get_api_api_docs_redoc(request_options=request_options)
        return _response.data

    def get_api_api_docs_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_api_api_docs_health()
        """
        _response = self._raw_client.get_api_api_docs_health(request_options=request_options)
        return _response.data

    def get_agent_id(
        self,
        agent_id: str,
        *,
        project_id: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        project_id : typing.Optional[str]

        role : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_agent_id(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.get_agent_id(
            agent_id, project_id=project_id, role=role, request_options=request_options
        )
        return _response.data

    def post_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_batch()
        """
        _response = self._raw_client.post_batch(request_options=request_options)
        return _response.data

    def get_project_project_id(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_project_project_id(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_project_project_id(project_id, request_options=request_options)
        return _response.data

    def post_batch_assign(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_batch_assign()
        """
        _response = self._raw_client.post_batch_assign(request_options=request_options)
        return _response.data

    def put_project_id_role(
        self,
        project_id: str,
        role: str,
        *,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        has_custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        has_custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_project_id_role(
            project_id="projectId",
            role="role",
        )
        """
        _response = self._raw_client.put_project_id_role(
            project_id,
            role,
            agent_config_id=agent_config_id,
            custom_tools=custom_tools,
            has_custom_tools=has_custom_tools,
            request_options=request_options,
        )
        return _response.data

    def delete_project_id_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_project_id_role(
            project_id="projectId",
            role="role",
        )
        """
        _response = self._raw_client.delete_project_id_role(project_id, role, request_options=request_options)
        return _response.data

    def get_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_configs()
        """
        _response = self._raw_client.get_configs(request_options=request_options)
        return _response.data

    def post_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_configs()
        """
        _response = self._raw_client.post_configs(request_options=request_options)
        return _response.data

    def put_configs_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.put_configs_id(
            id="id",
        )
        """
        _response = self._raw_client.put_configs_id(id, request_options=request_options)
        return _response.data

    def delete_configs_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.delete_configs_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_configs_id(id, request_options=request_options)
        return _response.data

    def get_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_id(
            id="id",
        )
        """
        _response = self._raw_client.get_id(id, request_options=request_options)
        return _response.data

    def put_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_id(
            id="id",
        )
        """
        _response = self._raw_client.put_id(
            id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            description=description,
            agents=agents,
            request_options=request_options,
        )
        return _response.data

    def delete_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.delete_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_id(id, request_options=request_options)
        return _response.data

    def delete_session(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_session()
        """
        _response = self._raw_client.delete_session(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    def post_id_spawn(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_id_spawn(
            id="id",
        )
        """
        _response = self._raw_client.post_id_spawn(id, project_id=project_id, request_options=request_options)
        return _response.data

    def put_id_status(
        self,
        id: str,
        *,
        status: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        status : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_id_status(
            id="id",
        )
        """
        _response = self._raw_client.put_id_status(id, status=status, request_options=request_options)
        return _response.data

    def post_id_abort(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_id_abort(
            id="id",
        )
        """
        _response = self._raw_client.post_id_abort(id, project_id=project_id, request_options=request_options)
        return _response.data

    def post_id_clear_session(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        old_session_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        old_session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_id_clear_session(
            id="id",
        )
        """
        _response = self._raw_client.post_id_clear_session(
            id, project_id=project_id, old_session_id=old_session_id, request_options=request_options
        )
        return _response.data

    def get_capabilities(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_capabilities()
        """
        _response = self._raw_client.get_capabilities(request_options=request_options)
        return _response.data

    def post_capabilities(
        self,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_capabilities()
        """
        _response = self._raw_client.post_capabilities(id=id, name=name, request_options=request_options)
        return _response.data

    def post_execute(
        self,
        *,
        workflow: typing.Optional[typing.Any] = OMIT,
        thread_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        start_new_conversation: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        workflow : typing.Optional[typing.Any]

        thread_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        start_new_conversation : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_execute()
        """
        _response = self._raw_client.post_execute(
            workflow=workflow,
            thread_id=thread_id,
            project_id=project_id,
            start_new_conversation=start_new_conversation,
            request_options=request_options,
        )
        return _response.data

    def put_capabilities_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_capabilities_id(
            id_path_param="id",
        )
        """
        _response = self._raw_client.put_capabilities_id(
            id_path_param, id=id, metadata=metadata, request_options=request_options
        )
        return _response.data

    def delete_capabilities_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.delete_capabilities_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_capabilities_id(id, request_options=request_options)
        return _response.data

    def get_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_models()
        """
        _response = self._raw_client.get_models(request_options=request_options)
        return _response.data

    def post_cancel(
        self, *, session_id: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_cancel()
        """
        _response = self._raw_client.post_cancel(session_id=session_id, request_options=request_options)
        return _response.data

    def get_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_status()
        """
        _response = self._raw_client.get_status(request_options=request_options)
        return _response.data

    def get_conversation_session_id(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_conversation_session_id(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_conversation_session_id(session_id, request_options=request_options)
        return _response.data

    def get_json(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_json()
        """
        _response = self._raw_client.get_json(request_options=request_options)
        return _response.data

    def get_swagger(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_swagger()
        """
        _response = self._raw_client.get_swagger(request_options=request_options)
        return _response.data

    def get_redoc(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_redoc()
        """
        _response = self._raw_client.get_redoc(request_options=request_options)
        return _response.data

    def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_health()
        """
        _response = self._raw_client.get_health(request_options=request_options)
        return _response.data

    def post_launch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_launch()
        """
        _response = self._raw_client.post_launch(request_options=request_options)
        return _response.data

    def post_test_env(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_test_env()
        """
        _response = self._raw_client.post_test_env(request_options=request_options)
        return _response.data

    def get_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_system()
        """
        _response = self._raw_client.get_system(request_options=request_options)
        return _response.data

    def post_system(
        self,
        *,
        session_id: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_system()
        """
        _response = self._raw_client.post_system(
            session_id=session_id, content=content, type=type, request_options=request_options
        )
        return _response.data

    def put_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_system()
        """
        _response = self._raw_client.put_system(request_options=request_options)
        return _response.data

    def get_master(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_master()
        """
        _response = self._raw_client.get_master(request_options=request_options)
        return _response.data

    def get_export(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_export()
        """
        _response = self._raw_client.get_export(request_options=request_options)
        return _response.data

    def post_import(
        self,
        *,
        data: typing.Optional[typing.Any] = OMIT,
        mcp_servers: typing.Optional[typing.Any] = OMIT,
        team: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        data : typing.Optional[typing.Any]

        mcp_servers : typing.Optional[typing.Any]

        team : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_import()
        """
        _response = self._raw_client.post_import(
            data=data, mcp_servers=mcp_servers, team=team, request_options=request_options
        )
        return _response.data

    def get_checkpointer(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_checkpointer()
        """
        _response = self._raw_client.get_checkpointer(request_options=request_options)
        return _response.data

    def get_status_thread_id(self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_status_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.get_status_thread_id(thread_id, request_options=request_options)
        return _response.data

    def post_status_thread_id(
        self,
        thread_id: str,
        *,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_status_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.post_status_thread_id(thread_id, steps=steps, request_options=request_options)
        return _response.data

    def get_workflows(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_workflows()
        """
        _response = self._raw_client.get_workflows(request_options=request_options)
        return _response.data

    def delete_workflows(
        self,
        *,
        thread_ids: typing.Optional[typing.Any] = OMIT,
        days_old: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_ids : typing.Optional[typing.Any]

        days_old : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_workflows()
        """
        _response = self._raw_client.delete_workflows(
            thread_ids=thread_ids, days_old=days_old, request_options=request_options
        )
        return _response.data

    def get_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_events()
        """
        _response = self._raw_client.get_events(request_options=request_options)
        return _response.data

    def delete_workflows_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_workflows_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.delete_workflows_thread_id(thread_id, request_options=request_options)
        return _response.data

    def get_roles_project_id(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_roles_project_id(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_roles_project_id(project_id, request_options=request_options)
        return _response.data

    def post_async(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_async()
        """
        _response = self._raw_client.post_async(request_options=request_options)
        return _response.data

    def get_stream_thread_id(self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_stream_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.get_stream_thread_id(thread_id, request_options=request_options)
        return _response.data

    def get_generate(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_generate()
        """
        _response = self._raw_client.get_generate(request_options=request_options)
        return _response.data

    def get_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_tools()
        """
        _response = self._raw_client.get_tools(request_options=request_options)
        return _response.data

    def get_batch_id_status(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_batch_id_status(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.get_batch_id_status(batch_id, request_options=request_options)
        return _response.data

    def post_batch_id_abort(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_batch_id_abort(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.post_batch_id_abort(batch_id, request_options=request_options)
        return _response.data

    def post_mention(
        self,
        *,
        message: typing.Optional[typing.Any] = OMIT,
        from_agent_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        target_project_id: typing.Optional[typing.Any] = OMIT,
        wait: typing.Optional[typing.Any] = OMIT,
        timeout: typing.Optional[typing.Any] = OMIT,
        format: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        message : typing.Optional[typing.Any]

        from_agent_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        target_project_id : typing.Optional[typing.Any]

        wait : typing.Optional[typing.Any]

        timeout : typing.Optional[typing.Any]

        format : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_mention()
        """
        _response = self._raw_client.post_mention(
            message=message,
            from_agent_id=from_agent_id,
            project_id=project_id,
            target_project_id=target_project_id,
            wait=wait,
            timeout=timeout,
            format=format,
            request_options=request_options,
        )
        return _response.data

    def delete_sessions_project_id_agent_id(
        self, project_id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_sessions_project_id_agent_id(
            project_id="projectId",
            agent_id="agentId",
        )
        """
        _response = self._raw_client.delete_sessions_project_id_agent_id(
            project_id, agent_id, request_options=request_options
        )
        return _response.data

    def post_abort(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_abort()
        """
        _response = self._raw_client.post_abort(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_config()
        """
        _response = self._raw_client.get_config(request_options=request_options)
        return _response.data

    def put_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_config()
        """
        _response = self._raw_client.put_config(request_options=request_options)
        return _response.data

    def post_reset(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_reset()
        """
        _response = self._raw_client.post_reset(request_options=request_options)
        return _response.data

    def post_test(
        self,
        *,
        text: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        text : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_test()
        """
        _response = self._raw_client.post_test(text=text, context=context, request_options=request_options)
        return _response.data

    def get_search(
        self, *, tags: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tags : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_search()
        """
        _response = self._raw_client.get_search(tags=tags, request_options=request_options)
        return _response.data

    def post_servers(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        command: typing.Optional[typing.Any] = OMIT,
        args: typing.Optional[typing.Any] = OMIT,
        env: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        command : typing.Optional[typing.Any]

        args : typing.Optional[typing.Any]

        env : typing.Optional[typing.Any]

        enabled : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_servers()
        """
        _response = self._raw_client.post_servers(
            name=name, command=command, args=args, env=env, enabled=enabled, request_options=request_options
        )
        return _response.data

    def put_servers_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_servers_id(
            id="id",
        )
        """
        _response = self._raw_client.put_servers_id(id, name=name, request_options=request_options)
        return _response.data

    def delete_servers_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.delete_servers_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_servers_id(id, request_options=request_options)
        return _response.data

    def get_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_hooks()
        """
        _response = self._raw_client.get_hooks(project_path=project_path, request_options=request_options)
        return _response.data

    def put_hooks(
        self,
        *,
        project_path: typing.Optional[str] = None,
        location: typing.Optional[typing.Any] = OMIT,
        hooks: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        location : typing.Optional[typing.Any]

        hooks : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_hooks()
        """
        _response = self._raw_client.put_hooks(
            project_path=project_path, location=location, hooks=hooks, request_options=request_options
        )
        return _response.data

    def get_mcp_servers(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_mcp_servers()
        """
        _response = self._raw_client.get_mcp_servers(request_options=request_options)
        return _response.data

    def get_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_teams()
        """
        _response = self._raw_client.get_teams(request_options=request_options)
        return _response.data

    def post_teams(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_teams()
        """
        _response = self._raw_client.post_teams(
            name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    def get_playground_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_playground_defaults()
        """
        _response = self._raw_client.get_playground_defaults(request_options=request_options)
        return _response.data

    def get_playground(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_playground()
        """
        _response = self._raw_client.get_playground(request_options=request_options)
        return _response.data

    def put_playground(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_playground()
        """
        _response = self._raw_client.put_playground(settings=settings, request_options=request_options)
        return _response.data

    def get_all_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_all_hooks()
        """
        _response = self._raw_client.get_all_hooks(project_path=project_path, request_options=request_options)
        return _response.data

    def get_claude_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_claude_defaults()
        """
        _response = self._raw_client.get_claude_defaults(request_options=request_options)
        return _response.data

    def put_claude_defaults(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_claude_defaults()
        """
        _response = self._raw_client.put_claude_defaults(settings=settings, request_options=request_options)
        return _response.data

    def get_telemetry(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_telemetry()
        """
        _response = self._raw_client.get_telemetry(request_options=request_options)
        return _response.data

    def put_telemetry(
        self,
        *,
        enable_telemetry: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        enable_telemetry : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_telemetry()
        """
        _response = self._raw_client.put_telemetry(enable_telemetry=enable_telemetry, request_options=request_options)
        return _response.data

    def get_claude_instructions(
        self,
        *,
        project_path: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_claude_instructions()
        """
        _response = self._raw_client.get_claude_instructions(
            project_path=project_path, scope=scope, request_options=request_options
        )
        return _response.data

    def put_claude_instructions(
        self,
        *,
        scope: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        scope : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_claude_instructions()
        """
        _response = self._raw_client.put_claude_instructions(
            scope=scope, content=content, project_path=project_path, request_options=request_options
        )
        return _response.data

    def get_namespaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_namespaces()
        """
        _response = self._raw_client.get_namespaces(request_options=request_options)
        return _response.data

    def get_items(
        self,
        *,
        namespace: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : typing.Optional[str]

        search : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_items()
        """
        _response = self._raw_client.get_items(
            namespace=namespace, search=search, limit=limit, request_options=request_options
        )
        return _response.data

    def get_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_item_namespace_key(
            namespace="namespace",
            key="key",
        )
        """
        _response = self._raw_client.get_item_namespace_key(namespace, key, request_options=request_options)
        return _response.data

    def post_item_namespace_key(
        self,
        namespace: str,
        key: str,
        *,
        value: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        encrypt: typing.Optional[typing.Any] = OMIT,
        ttl: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        value : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        encrypt : typing.Optional[typing.Any]

        ttl : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_item_namespace_key(
            namespace="namespace",
            key="key",
        )
        """
        _response = self._raw_client.post_item_namespace_key(
            namespace, key, value=value, type=type, encrypt=encrypt, ttl=ttl, request_options=request_options
        )
        return _response.data

    def delete_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_item_namespace_key(
            namespace="namespace",
            key="key",
        )
        """
        _response = self._raw_client.delete_item_namespace_key(namespace, key, request_options=request_options)
        return _response.data

    def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_stats()
        """
        _response = self._raw_client.get_stats(request_options=request_options)
        return _response.data

    def post_vacuum(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_vacuum()
        """
        _response = self._raw_client.post_vacuum(request_options=request_options)
        return _response.data

    def post_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_backup()
        """
        _response = self._raw_client.post_backup(request_options=request_options)
        return _response.data

    def post_initialize(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_initialize()
        """
        _response = self._raw_client.post_initialize(request_options=request_options)
        return _response.data

    def post_id_agents(
        self,
        id: str,
        *,
        role: typing.Optional[typing.Any] = OMIT,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : typing.Optional[typing.Any]

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_id_agents(
            id="id",
        )
        """
        _response = self._raw_client.post_id_agents(
            id, role=role, agent_config_id=agent_config_id, custom_tools=custom_tools, request_options=request_options
        )
        return _response.data

    def delete_id_agents_role(
        self, id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_id_agents_role(
            id="id",
            role="role",
        )
        """
        _response = self._raw_client.delete_id_agents_role(id, role, request_options=request_options)
        return _response.data

    def get_id_agents_short_ids(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_id_agents_short_ids(
            id="id",
        )
        """
        _response = self._raw_client.get_id_agents_short_ids(id, request_options=request_options)
        return _response.data

    def post_id_team_template(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_id_team_template(
            id="id",
        )
        """
        _response = self._raw_client.post_id_team_template(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def get_id_sessions(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_id_sessions(
            id="id",
        )
        """
        _response = self._raw_client.get_id_sessions(id, request_options=request_options)
        return _response.data

    def get_id_agents_agent_id_session(
        self, id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_id_agents_agent_id_session(
            id="id",
            agent_id="agentId",
        )
        """
        _response = self._raw_client.get_id_agents_agent_id_session(id, agent_id, request_options=request_options)
        return _response.data

    def get_id_sessions_session_id_messages(
        self,
        id: str,
        session_id: str,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_id_sessions_session_id_messages(
            id="id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_id_sessions_session_id_messages(
            id, session_id, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    def delete_id_sessions_session_id(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_id_sessions_session_id(
            id="id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.delete_id_sessions_session_id(id, session_id, request_options=request_options)
        return _response.data

    def get_id_sessions_session_id_export(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_id_sessions_session_id_export(
            id="id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_id_sessions_session_id_export(id, session_id, request_options=request_options)
        return _response.data

    def get_process_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_process_stats()
        """
        _response = self._raw_client.get_process_stats(request_options=request_options)
        return _response.data

    def post_detect_command(
        self, *, command: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        command : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_detect_command()
        """
        _response = self._raw_client.post_detect_command(command=command, request_options=request_options)
        return _response.data

    def post_check_path(
        self, *, path: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_check_path()
        """
        _response = self._raw_client.post_check_path(path=path, request_options=request_options)
        return _response.data

    def post_id_clone(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_id_clone(
            id="id",
        )
        """
        _response = self._raw_client.post_id_clone(id, name=name, request_options=request_options)
        return _response.data

    def get_presets(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_presets()
        """
        _response = self._raw_client.get_presets(request_options=request_options)
        return _response.data

    def get_agents_agent_id(self, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_agents_agent_id(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.get_agents_agent_id(agent_id, request_options=request_options)
        return _response.data

    def put_agents_agent_id(
        self,
        agent_id: str,
        *,
        permissions: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        permissions : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_agents_agent_id(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.put_agents_agent_id(
            agent_id, permissions=permissions, request_options=request_options
        )
        return _response.data

    def post_agents_agent_id_preset(
        self,
        agent_id: str,
        *,
        preset_name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        preset_name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_agents_agent_id_preset(
            agent_id="agentId",
        )
        """
        _response = self._raw_client.post_agents_agent_id_preset(
            agent_id, preset_name=preset_name, request_options=request_options
        )
        return _response.data

    def get_projects_project_id_agents_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_projects_project_id_agents_role(
            project_id="projectId",
            role="role",
        )
        """
        _response = self._raw_client.get_projects_project_id_agents_role(
            project_id, role, request_options=request_options
        )
        return _response.data

    def post_validate(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_validate()
        """
        _response = self._raw_client.post_validate(
            name=name, metadata=metadata, steps=steps, request_options=request_options
        )
        return _response.data

    def get_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_permissions()
        """
        _response = self._raw_client.get_permissions(request_options=request_options)
        return _response.data

    def get_check_tool_name(self, tool_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        tool_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_check_tool_name(
            tool_name="toolName",
        )
        """
        _response = self._raw_client.get_check_tool_name(tool_name, request_options=request_options)
        return _response.data

    def get_thread_id(
        self,
        thread_id: str,
        *,
        consolidate_loops: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        consolidate_loops : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.get_thread_id(
            thread_id, consolidate_loops=consolidate_loops, request_options=request_options
        )
        return _response.data

    def post_executed_thread_id(
        self,
        thread_id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_executed_thread_id(
            thread_id="threadId",
        )
        """
        _response = self._raw_client.post_executed_thread_id(
            thread_id, name=name, description=description, project_id=project_id, request_options=request_options
        )
        return _response.data

    def post_executed_bulk(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        thread_ids: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        thread_ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_executed_bulk()
        """
        _response = self._raw_client.post_executed_bulk(
            project_id=project_id, thread_ids=thread_ids, request_options=request_options
        )
        return _response.data

    def get_executed_available(
        self, *, project_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_executed_available()
        """
        _response = self._raw_client.get_executed_available(project_id=project_id, request_options=request_options)
        return _response.data

    def get_saved_search(
        self, *, tags: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tags : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_saved_search()
        """
        _response = self._raw_client.get_saved_search(tags=tags, request_options=request_options)
        return _response.data

    def get_saved_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_saved_health()
        """
        _response = self._raw_client.get_saved_health(request_options=request_options)
        return _response.data

    def post_saved(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        definition: typing.Optional[typing.Any] = OMIT,
        scope: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        definition : typing.Optional[typing.Any]

        scope : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_saved()
        """
        _response = self._raw_client.post_saved(
            name=name, definition=definition, scope=scope, project_id=project_id, request_options=request_options
        )
        return _response.data

    def get_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.get_saved_id(
            id="id",
        )
        """
        _response = self._raw_client.get_saved_id(id, request_options=request_options)
        return _response.data

    def put_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.put_saved_id(
            id="id",
        )
        """
        _response = self._raw_client.put_saved_id(id, request_options=request_options)
        return _response.data

    def delete_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = FernApi()
        client.delete_saved_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_saved_id(id, request_options=request_options)
        return _response.data

    def post_saved_bulk(
        self, *, workflows: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        workflows : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_saved_bulk()
        """
        _response = self._raw_client.post_saved_bulk(workflows=workflows, request_options=request_options)
        return _response.data

    def delete_saved_bulk(
        self, *, ids: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_saved_bulk()
        """
        _response = self._raw_client.delete_saved_bulk(ids=ids, request_options=request_options)
        return _response.data

    def post_bulk(
        self, *, workflows: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        workflows : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_bulk()
        """
        _response = self._raw_client.post_bulk(workflows=workflows, request_options=request_options)
        return _response.data

    def delete_bulk(
        self, *, ids: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_bulk()
        """
        _response = self._raw_client.delete_bulk(ids=ids, request_options=request_options)
        return _response.data

    def get_project_id(
        self,
        project_id: str,
        *,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_project_id(
            project_id="projectId",
        )
        """
        _response = self._raw_client.get_project_id(
            project_id, include_agents=include_agents, include_roles=include_roles, request_options=request_options
        )
        return _response.data

    def post_refresh(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_refresh()
        """
        _response = self._raw_client.post_refresh(request_options=request_options)
        return _response.data

    @property
    def workflow_execution(self):
        if self._workflow_execution is None:
            from .workflow_execution.client import WorkflowExecutionClient

            self._workflow_execution = WorkflowExecutionClient(client_wrapper=self._client_wrapper)
        return self._workflow_execution

    @property
    def workflow_management(self):
        if self._workflow_management is None:
            from .workflow_management.client import WorkflowManagementClient

            self._workflow_management = WorkflowManagementClient(client_wrapper=self._client_wrapper)
        return self._workflow_management


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._workflow_execution: typing.Optional[AsyncWorkflowExecutionClient] = None
        self._workflow_management: typing.Optional[AsyncWorkflowManagementClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get(
        self,
        *,
        project_id: typing.Optional[str] = None,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetResponse:
        """


        Parameters
        ----------
        project_id : typing.Optional[str]

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            project_id=project_id,
            include_agents=include_agents,
            include_roles=include_roles,
            request_options=request_options,
        )
        return _response.data

    async def post(
        self,
        *,
        workflow: PostRequestWorkflow,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        thread_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        force_new_session: typing.Optional[typing.Any] = OMIT,
        path: typing.Optional[typing.Any] = OMIT,
        interactive: typing.Optional[typing.Any] = OMIT,
        capture_area: typing.Optional[typing.Any] = OMIT,
        base64data: typing.Optional[typing.Any] = OMIT,
        width: typing.Optional[typing.Any] = OMIT,
        height: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        start_new_conversation: typing.Optional[typing.Any] = OMIT,
        definition: typing.Optional[typing.Any] = OMIT,
        scope: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostResponse:
        """


        Parameters
        ----------
        workflow : PostRequestWorkflow

        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        thread_id : typing.Optional[str]
            Resume existing workflow

        project_id : typing.Optional[str]
            Project context

        content : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        force_new_session : typing.Optional[typing.Any]

        path : typing.Optional[typing.Any]

        interactive : typing.Optional[typing.Any]

        capture_area : typing.Optional[typing.Any]

        base64data : typing.Optional[typing.Any]

        width : typing.Optional[typing.Any]

        height : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        start_new_conversation : typing.Optional[typing.Any]

        definition : typing.Optional[typing.Any]

        scope : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, WorkflowStep

        client = AsyncFernApi()


        async def main() -> None:
            await client.post(
                workflow=WorkflowStep(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post(
            workflow=workflow,
            id=id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            thread_id=thread_id,
            project_id=project_id,
            content=content,
            agent_id=agent_id,
            project_path=project_path,
            force_new_session=force_new_session,
            path=path,
            interactive=interactive,
            capture_area=capture_area,
            base64data=base64data,
            width=width,
            height=height,
            description=description,
            agents=agents,
            start_new_conversation=start_new_conversation,
            definition=definition,
            scope=scope,
            metadata=metadata,
            steps=steps,
            request_options=request_options,
        )
        return _response.data

    async def get_api_agents(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_agents()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_agents(request_options=request_options)
        return _response.data

    async def post_api_agents(
        self,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_agents()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_agents(
            id=id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            request_options=request_options,
        )
        return _response.data

    async def get_api_agents_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_agents_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_agents_id(id, request_options=request_options)
        return _response.data

    async def put_api_agents_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_agents_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_agents_id(
            id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            request_options=request_options,
        )
        return _response.data

    async def delete_api_agents_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_agents_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_agents_id(id, request_options=request_options)
        return _response.data

    async def delete_api_agents_session(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_agents_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_agents_session(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    async def post_api_agents_id_spawn(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_agents_id_spawn(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_agents_id_spawn(
            id, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def put_api_agents_id_status(
        self,
        id: str,
        *,
        status: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        status : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_agents_id_status(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_agents_id_status(id, status=status, request_options=request_options)
        return _response.data

    async def post_api_agents_id_abort(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_agents_id_abort(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_agents_id_abort(
            id, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def post_api_agents_id_clear_session(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        old_session_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        old_session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_agents_id_clear_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_agents_id_clear_session(
            id, project_id=project_id, old_session_id=old_session_id, request_options=request_options
        )
        return _response.data

    async def get_api_agent_roles_agent_id(
        self,
        agent_id: str,
        *,
        project_id: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        project_id : typing.Optional[str]

        role : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_agent_roles_agent_id(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_agent_roles_agent_id(
            agent_id, project_id=project_id, role=role, request_options=request_options
        )
        return _response.data

    async def post_api_agent_roles_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_agent_roles_batch()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_agent_roles_batch(request_options=request_options)
        return _response.data

    async def get_api_agent_roles_project_project_id(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_agent_roles_project_project_id(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_agent_roles_project_project_id(
            project_id, request_options=request_options
        )
        return _response.data

    async def post_api_agent_roles_batch_assign(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_agent_roles_batch_assign()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_agent_roles_batch_assign(request_options=request_options)
        return _response.data

    async def put_api_agent_roles_project_id_role(
        self,
        project_id: str,
        role: str,
        *,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        has_custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        has_custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_agent_roles_project_id_role(
                project_id="projectId",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_agent_roles_project_id_role(
            project_id,
            role,
            agent_config_id=agent_config_id,
            custom_tools=custom_tools,
            has_custom_tools=has_custom_tools,
            request_options=request_options,
        )
        return _response.data

    async def delete_api_agent_roles_project_id_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_agent_roles_project_id_role(
                project_id="projectId",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_agent_roles_project_id_role(
            project_id, role, request_options=request_options
        )
        return _response.data

    async def get_api_agent_roles_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_agent_roles_configs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_agent_roles_configs(request_options=request_options)
        return _response.data

    async def post_api_agent_roles_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_agent_roles_configs()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_agent_roles_configs(request_options=request_options)
        return _response.data

    async def put_api_agent_roles_configs_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_agent_roles_configs_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_agent_roles_configs_id(id, request_options=request_options)
        return _response.data

    async def delete_api_agent_roles_configs_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_agent_roles_configs_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_agent_roles_configs_id(id, request_options=request_options)
        return _response.data

    async def get_api_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_teams(request_options=request_options)
        return _response.data

    async def post_api_teams(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_teams(
            name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    async def get_api_teams_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_teams_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_teams_id(id, request_options=request_options)
        return _response.data

    async def put_api_teams_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_teams_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_teams_id(
            id, name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    async def delete_api_teams_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_teams_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_teams_id(id, request_options=request_options)
        return _response.data

    async def post_api_teams_id_spawn(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_teams_id_spawn(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_teams_id_spawn(
            id, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def post_api_teams_id_clone(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_teams_id_clone(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_teams_id_clone(id, name=name, request_options=request_options)
        return _response.data

    async def post_api_teams_import(
        self, *, team: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        team : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_teams_import()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_teams_import(team=team, request_options=request_options)
        return _response.data

    async def post_api_messages_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_messages_batch()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_messages_batch(request_options=request_options)
        return _response.data

    async def get_api_messages_batch_batch_id_status(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_messages_batch_batch_id_status(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_messages_batch_batch_id_status(
            batch_id, request_options=request_options
        )
        return _response.data

    async def post_api_messages_batch_batch_id_abort(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_messages_batch_batch_id_abort(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_messages_batch_batch_id_abort(
            batch_id, request_options=request_options
        )
        return _response.data

    async def post_api_messages(
        self,
        *,
        content: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        force_new_session: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        content : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        force_new_session : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_messages()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_messages(
            content=content,
            project_id=project_id,
            agent_id=agent_id,
            project_path=project_path,
            role=role,
            force_new_session=force_new_session,
            request_options=request_options,
        )
        return _response.data

    async def post_api_messages_mention(
        self,
        *,
        message: typing.Optional[typing.Any] = OMIT,
        from_agent_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        target_project_id: typing.Optional[typing.Any] = OMIT,
        wait: typing.Optional[typing.Any] = OMIT,
        timeout: typing.Optional[typing.Any] = OMIT,
        format: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        message : typing.Optional[typing.Any]

        from_agent_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        target_project_id : typing.Optional[typing.Any]

        wait : typing.Optional[typing.Any]

        timeout : typing.Optional[typing.Any]

        format : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_messages_mention()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_messages_mention(
            message=message,
            from_agent_id=from_agent_id,
            project_id=project_id,
            target_project_id=target_project_id,
            wait=wait,
            timeout=timeout,
            format=format,
            request_options=request_options,
        )
        return _response.data

    async def delete_api_messages_sessions_project_id_agent_id(
        self, project_id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_messages_sessions_project_id_agent_id(
                project_id="projectId",
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_messages_sessions_project_id_agent_id(
            project_id, agent_id, request_options=request_options
        )
        return _response.data

    async def post_api_messages_system(
        self,
        *,
        session_id: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_messages_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_messages_system(
            session_id=session_id, content=content, type=type, request_options=request_options
        )
        return _response.data

    async def post_api_messages_abort(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_messages_abort()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_messages_abort(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    async def get_api_invoke_roles_project_id(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_invoke_roles_project_id(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_invoke_roles_project_id(project_id, request_options=request_options)
        return _response.data

    async def post_api_invoke_async(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_invoke_async()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_invoke_async(request_options=request_options)
        return _response.data

    async def get_api_invoke_stream_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_invoke_stream_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_invoke_stream_thread_id(thread_id, request_options=request_options)
        return _response.data

    async def get_api_invoke_status_status_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_invoke_status_status_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_invoke_status_status_thread_id(
            thread_id, request_options=request_options
        )
        return _response.data

    async def post_api_invoke_status_status_thread_id(
        self,
        thread_id: str,
        *,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_invoke_status_status_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_invoke_status_status_thread_id(
            thread_id, steps=steps, request_options=request_options
        )
        return _response.data

    async def get_api_invoke_status_workflows(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_invoke_status_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_invoke_status_workflows(request_options=request_options)
        return _response.data

    async def delete_api_invoke_status_workflows(
        self,
        *,
        thread_ids: typing.Optional[typing.Any] = OMIT,
        days_old: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_ids : typing.Optional[typing.Any]

        days_old : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_invoke_status_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_invoke_status_workflows(
            thread_ids=thread_ids, days_old=days_old, request_options=request_options
        )
        return _response.data

    async def get_api_invoke_status_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_invoke_status_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_invoke_status_events(request_options=request_options)
        return _response.data

    async def delete_api_invoke_status_workflows_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_invoke_status_workflows_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_invoke_status_workflows_thread_id(
            thread_id, request_options=request_options
        )
        return _response.data

    async def get_api_workflow_graph_thread_id(
        self,
        thread_id: str,
        *,
        consolidate_loops: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        consolidate_loops : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_workflow_graph_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_workflow_graph_thread_id(
            thread_id, consolidate_loops=consolidate_loops, request_options=request_options
        )
        return _response.data

    async def get_api_operator_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_operator_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_operator_config(request_options=request_options)
        return _response.data

    async def put_api_operator_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_operator_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_operator_config(request_options=request_options)
        return _response.data

    async def post_api_operator_reset(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_operator_reset()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_operator_reset(request_options=request_options)
        return _response.data

    async def post_api_operator_test(
        self,
        *,
        text: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        text : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_operator_test()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_operator_test(
            text=text, context=context, request_options=request_options
        )
        return _response.data

    async def get_api_system_process_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_system_process_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_system_process_stats(request_options=request_options)
        return _response.data

    async def get_api_system_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_system_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_system_health(request_options=request_options)
        return _response.data

    async def post_api_system_detect_command(
        self, *, command: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        command : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_system_detect_command()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_system_detect_command(
            command=command, request_options=request_options
        )
        return _response.data

    async def post_api_system_check_path(
        self, *, path: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_system_check_path()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_system_check_path(path=path, request_options=request_options)
        return _response.data

    async def get_api_settings_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_system(request_options=request_options)
        return _response.data

    async def put_api_settings_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_settings_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_settings_system(request_options=request_options)
        return _response.data

    async def get_api_settings_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_hooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_hooks(
            project_path=project_path, request_options=request_options
        )
        return _response.data

    async def put_api_settings_hooks(
        self,
        *,
        project_path: typing.Optional[str] = None,
        location: typing.Optional[typing.Any] = OMIT,
        hooks: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        location : typing.Optional[typing.Any]

        hooks : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_settings_hooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_settings_hooks(
            project_path=project_path, location=location, hooks=hooks, request_options=request_options
        )
        return _response.data

    async def get_api_settings_mcp_servers(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_mcp_servers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_mcp_servers(request_options=request_options)
        return _response.data

    async def get_api_settings_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_models(request_options=request_options)
        return _response.data

    async def get_api_settings_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_teams(request_options=request_options)
        return _response.data

    async def post_api_settings_teams(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_settings_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_settings_teams(
            name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    async def get_api_settings_playground_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_playground_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_playground_defaults(request_options=request_options)
        return _response.data

    async def get_api_settings_playground(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_playground()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_playground(request_options=request_options)
        return _response.data

    async def put_api_settings_playground(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_settings_playground()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_settings_playground(
            settings=settings, request_options=request_options
        )
        return _response.data

    async def get_api_settings_all_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_all_hooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_all_hooks(
            project_path=project_path, request_options=request_options
        )
        return _response.data

    async def get_api_settings_claude_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_claude_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_claude_defaults(request_options=request_options)
        return _response.data

    async def put_api_settings_claude_defaults(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_settings_claude_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_settings_claude_defaults(
            settings=settings, request_options=request_options
        )
        return _response.data

    async def get_api_settings_telemetry(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_telemetry()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_telemetry(request_options=request_options)
        return _response.data

    async def put_api_settings_telemetry(
        self,
        *,
        enable_telemetry: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        enable_telemetry : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_settings_telemetry()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_settings_telemetry(
            enable_telemetry=enable_telemetry, request_options=request_options
        )
        return _response.data

    async def get_api_settings_claude_instructions(
        self,
        *,
        project_path: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_claude_instructions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_claude_instructions(
            project_path=project_path, scope=scope, request_options=request_options
        )
        return _response.data

    async def put_api_settings_claude_instructions(
        self,
        *,
        scope: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        scope : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_settings_claude_instructions()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_settings_claude_instructions(
            scope=scope, content=content, project_path=project_path, request_options=request_options
        )
        return _response.data

    async def get_api_settings_mcp(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_mcp()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_mcp(request_options=request_options)
        return _response.data

    async def post_api_settings_mcp_servers(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        command: typing.Optional[typing.Any] = OMIT,
        args: typing.Optional[typing.Any] = OMIT,
        env: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        command : typing.Optional[typing.Any]

        args : typing.Optional[typing.Any]

        env : typing.Optional[typing.Any]

        enabled : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_settings_mcp_servers()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_settings_mcp_servers(
            name=name, command=command, args=args, env=env, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def put_api_settings_mcp_servers_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_settings_mcp_servers_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_settings_mcp_servers_id(
            id, name=name, request_options=request_options
        )
        return _response.data

    async def delete_api_settings_mcp_servers_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_settings_mcp_servers_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_settings_mcp_servers_id(id, request_options=request_options)
        return _response.data

    async def post_api_settings_mcp_import(
        self,
        *,
        mcp_servers: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        mcp_servers : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_settings_mcp_import()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_settings_mcp_import(
            mcp_servers=mcp_servers, request_options=request_options
        )
        return _response.data

    async def get_api_settings_mcp_export(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_mcp_export()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_mcp_export(request_options=request_options)
        return _response.data

    async def get_api_settings_mcp_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_settings_mcp_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_settings_mcp_config(request_options=request_options)
        return _response.data

    async def get_api_mcp_config_generate(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_mcp_config_generate()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_mcp_config_generate(request_options=request_options)
        return _response.data

    async def get_api_mcp_config_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_mcp_config_tools()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_mcp_config_tools(request_options=request_options)
        return _response.data

    async def post_api_studio_intelligence_initialize(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_studio_intelligence_initialize()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_studio_intelligence_initialize(request_options=request_options)
        return _response.data

    async def get_api_studio_intelligence_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_intelligence_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_intelligence_status(request_options=request_options)
        return _response.data

    async def post_api_screenshot(
        self,
        *,
        path: typing.Optional[typing.Any] = OMIT,
        interactive: typing.Optional[typing.Any] = OMIT,
        capture_area: typing.Optional[typing.Any] = OMIT,
        base64data: typing.Optional[typing.Any] = OMIT,
        width: typing.Optional[typing.Any] = OMIT,
        height: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        path : typing.Optional[typing.Any]

        interactive : typing.Optional[typing.Any]

        capture_area : typing.Optional[typing.Any]

        base64data : typing.Optional[typing.Any]

        width : typing.Optional[typing.Any]

        height : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_screenshot()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_screenshot(
            path=path,
            interactive=interactive,
            capture_area=capture_area,
            base64data=base64data,
            width=width,
            height=height,
            request_options=request_options,
        )
        return _response.data

    async def get_api_ai_capabilities(
        self, *, trigger: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        trigger : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_ai_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_ai_capabilities(trigger=trigger, request_options=request_options)
        return _response.data

    async def post_api_ai_capabilities(
        self,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_ai_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_ai_capabilities(id=id, name=name, request_options=request_options)
        return _response.data

    async def post_api_ai_execute(
        self,
        *,
        capability_id: typing.Optional[typing.Any] = OMIT,
        input: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        capability_id : typing.Optional[typing.Any]

        input : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_ai_execute()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_ai_execute(
            capability_id=capability_id, input=input, context=context, request_options=request_options
        )
        return _response.data

    async def put_api_ai_capabilities_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_ai_capabilities_id(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_ai_capabilities_id(
            id_path_param, id=id, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def delete_api_ai_capabilities_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_ai_capabilities_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_ai_capabilities_id(id, request_options=request_options)
        return _response.data

    async def get_api_ai_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_ai_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_ai_models(request_options=request_options)
        return _response.data

    async def post_api_ai_cancel(
        self, *, session_id: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_ai_cancel()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_ai_cancel(session_id=session_id, request_options=request_options)
        return _response.data

    async def get_api_ai_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_ai_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_ai_status(request_options=request_options)
        return _response.data

    async def get_api_ai_conversation_session_id(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_ai_conversation_session_id(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_ai_conversation_session_id(
            session_id, request_options=request_options
        )
        return _response.data

    async def post_api_langchain_execute(
        self,
        *,
        capability_id: typing.Optional[typing.Any] = OMIT,
        input: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        capability_id : typing.Optional[typing.Any]

        input : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_langchain_execute()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_langchain_execute(
            capability_id=capability_id, input=input, context=context, request_options=request_options
        )
        return _response.data

    async def get_api_langchain_capabilities(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_langchain_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_langchain_capabilities(request_options=request_options)
        return _response.data

    async def get_api_storage_namespaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_storage_namespaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_storage_namespaces(request_options=request_options)
        return _response.data

    async def get_api_storage_items(
        self,
        *,
        namespace: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : typing.Optional[str]

        search : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_storage_items()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_storage_items(
            namespace=namespace, search=search, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_api_storage_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_storage_item_namespace_key(
                namespace="namespace",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_storage_item_namespace_key(
            namespace, key, request_options=request_options
        )
        return _response.data

    async def post_api_storage_item_namespace_key(
        self,
        namespace: str,
        key: str,
        *,
        value: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        encrypt: typing.Optional[typing.Any] = OMIT,
        ttl: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        value : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        encrypt : typing.Optional[typing.Any]

        ttl : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_storage_item_namespace_key(
                namespace="namespace",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_storage_item_namespace_key(
            namespace, key, value=value, type=type, encrypt=encrypt, ttl=ttl, request_options=request_options
        )
        return _response.data

    async def delete_api_storage_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_storage_item_namespace_key(
                namespace="namespace",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_storage_item_namespace_key(
            namespace, key, request_options=request_options
        )
        return _response.data

    async def get_api_storage_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_storage_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_storage_stats(request_options=request_options)
        return _response.data

    async def post_api_storage_vacuum(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_storage_vacuum()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_storage_vacuum(request_options=request_options)
        return _response.data

    async def post_api_storage_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_storage_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_storage_backup(request_options=request_options)
        return _response.data

    async def get_api_workspace(
        self,
        *,
        project_id: typing.Optional[str] = None,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[str]

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_workspace()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_workspace(
            project_id=project_id,
            include_agents=include_agents,
            include_roles=include_roles,
            request_options=request_options,
        )
        return _response.data

    async def get_api_workspace_project_id(
        self,
        project_id: str,
        *,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_workspace_project_id(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_workspace_project_id(
            project_id, include_agents=include_agents, include_roles=include_roles, request_options=request_options
        )
        return _response.data

    async def post_api_workspace_refresh(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_workspace_refresh()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_workspace_refresh(request_options=request_options)
        return _response.data

    async def get_api_workspace_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_workspace_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_workspace_health(request_options=request_options)
        return _response.data

    async def get_api_session_search_search(
        self,
        *,
        file: typing.Optional[str] = None,
        types: typing.Optional[str] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        file : typing.Optional[str]

        types : typing.Optional[str]

        start_date : typing.Optional[str]

        end_date : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_session_search_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_session_search_search(
            file=file, types=types, start_date=start_date, end_date=end_date, request_options=request_options
        )
        return _response.data

    async def get_api_claude_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_claude_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_claude_projects(request_options=request_options)
        return _response.data

    async def post_api_claude_launch_launch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_claude_launch_launch()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_claude_launch_launch(request_options=request_options)
        return _response.data

    async def post_api_claude_launch_test_env(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_claude_launch_test_env()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_claude_launch_test_env(request_options=request_options)
        return _response.data

    async def get_api_studio_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_projects(request_options=request_options)
        return _response.data

    async def post_api_studio_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_studio_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_studio_projects(request_options=request_options)
        return _response.data

    async def get_api_studio_projects_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_projects_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_projects_id(id, request_options=request_options)
        return _response.data

    async def put_api_studio_projects_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_studio_projects_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_studio_projects_id(id, request_options=request_options)
        return _response.data

    async def delete_api_studio_projects_id(
        self,
        id: str,
        *,
        delete_workspace: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        delete_workspace : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_studio_projects_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_studio_projects_id(
            id, delete_workspace=delete_workspace, request_options=request_options
        )
        return _response.data

    async def post_api_studio_projects_id_agents(
        self,
        id: str,
        *,
        role: typing.Optional[typing.Any] = OMIT,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : typing.Optional[typing.Any]

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_studio_projects_id_agents(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_studio_projects_id_agents(
            id, role=role, agent_config_id=agent_config_id, custom_tools=custom_tools, request_options=request_options
        )
        return _response.data

    async def delete_api_studio_projects_id_agents_role(
        self, id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_studio_projects_id_agents_role(
                id="id",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_studio_projects_id_agents_role(
            id, role, request_options=request_options
        )
        return _response.data

    async def get_api_studio_projects_id_agents_short_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_projects_id_agents_short_ids(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_projects_id_agents_short_ids(
            id, request_options=request_options
        )
        return _response.data

    async def post_api_studio_projects_id_team_template(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_studio_projects_id_team_template(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_studio_projects_id_team_template(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def get_api_studio_projects_id_sessions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_projects_id_sessions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_projects_id_sessions(id, request_options=request_options)
        return _response.data

    async def get_api_studio_projects_id_agents_agent_id_session(
        self, id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_projects_id_agents_agent_id_session(
                id="id",
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_projects_id_agents_agent_id_session(
            id, agent_id, request_options=request_options
        )
        return _response.data

    async def get_api_studio_projects_id_sessions_session_id_messages(
        self,
        id: str,
        session_id: str,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_projects_id_sessions_session_id_messages(
                id="id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_projects_id_sessions_session_id_messages(
            id, session_id, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def delete_api_studio_projects_id_sessions_session_id(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_studio_projects_id_sessions_session_id(
                id="id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_studio_projects_id_sessions_session_id(
            id, session_id, request_options=request_options
        )
        return _response.data

    async def get_api_studio_projects_id_sessions_session_id_export(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_studio_projects_id_sessions_session_id_export(
                id="id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_studio_projects_id_sessions_session_id_export(
            id, session_id, request_options=request_options
        )
        return _response.data

    async def get_api_tool_permissions_presets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_tool_permissions_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_tool_permissions_presets(request_options=request_options)
        return _response.data

    async def get_api_tool_permissions_agents_agent_id(
        self, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_tool_permissions_agents_agent_id(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_tool_permissions_agents_agent_id(
            agent_id, request_options=request_options
        )
        return _response.data

    async def put_api_tool_permissions_agents_agent_id(
        self,
        agent_id: str,
        *,
        permissions: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        permissions : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_tool_permissions_agents_agent_id(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_tool_permissions_agents_agent_id(
            agent_id, permissions=permissions, request_options=request_options
        )
        return _response.data

    async def post_api_tool_permissions_agents_agent_id_preset(
        self,
        agent_id: str,
        *,
        preset_name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        preset_name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_tool_permissions_agents_agent_id_preset(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_tool_permissions_agents_agent_id_preset(
            agent_id, preset_name=preset_name, request_options=request_options
        )
        return _response.data

    async def get_api_tool_permissions_projects_project_id_agents_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_tool_permissions_projects_project_id_agents_role(
                project_id="projectId",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_tool_permissions_projects_project_id_agents_role(
            project_id, role, request_options=request_options
        )
        return _response.data

    async def post_api_tool_permissions_validate(
        self,
        *,
        tool_name: typing.Optional[typing.Any] = OMIT,
        args: typing.Optional[typing.Any] = OMIT,
        permissions: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        tool_name : typing.Optional[typing.Any]

        args : typing.Optional[typing.Any]

        permissions : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_tool_permissions_validate()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_tool_permissions_validate(
            tool_name=tool_name, args=args, permissions=permissions, request_options=request_options
        )
        return _response.data

    async def get_api_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_tools()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_tools(request_options=request_options)
        return _response.data

    async def get_api_tools_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_tools_permissions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_tools_permissions(request_options=request_options)
        return _response.data

    async def get_api_tools_check_tool_name(
        self, tool_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tool_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_tools_check_tool_name(
                tool_name="toolName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_tools_check_tool_name(tool_name, request_options=request_options)
        return _response.data

    async def post_api_workflows_validate(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_workflows_validate()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_workflows_validate(
            name=name, metadata=metadata, steps=steps, request_options=request_options
        )
        return _response.data

    async def post_api_workflows_execute(
        self,
        *,
        workflow: typing.Optional[typing.Any] = OMIT,
        thread_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        start_new_conversation: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        workflow : typing.Optional[typing.Any]

        thread_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        start_new_conversation : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_workflows_execute()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_workflows_execute(
            workflow=workflow,
            thread_id=thread_id,
            project_id=project_id,
            start_new_conversation=start_new_conversation,
            request_options=request_options,
        )
        return _response.data

    async def get_api_workflows_saved_search(
        self, *, tags: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tags : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_workflows_saved_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_workflows_saved_search(tags=tags, request_options=request_options)
        return _response.data

    async def get_api_workflows_saved_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_workflows_saved_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_workflows_saved_health(request_options=request_options)
        return _response.data

    async def post_api_workflows_saved(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        definition: typing.Optional[typing.Any] = OMIT,
        scope: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        definition : typing.Optional[typing.Any]

        scope : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_workflows_saved()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_workflows_saved(
            name=name, definition=definition, scope=scope, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def get_api_workflows_saved_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_workflows_saved_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_workflows_saved_id(id, request_options=request_options)
        return _response.data

    async def put_api_workflows_saved_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_api_workflows_saved_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_api_workflows_saved_id(id, request_options=request_options)
        return _response.data

    async def delete_api_workflows_saved_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_workflows_saved_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_workflows_saved_id(id, request_options=request_options)
        return _response.data

    async def post_api_workflows_saved_bulk(
        self, *, workflows: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        workflows : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_api_workflows_saved_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_api_workflows_saved_bulk(
            workflows=workflows, request_options=request_options
        )
        return _response.data

    async def delete_api_workflows_saved_bulk(
        self, *, ids: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_api_workflows_saved_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_workflows_saved_bulk(ids=ids, request_options=request_options)
        return _response.data

    async def get_api_health_checkpointer(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_health_checkpointer()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_health_checkpointer(request_options=request_options)
        return _response.data

    async def get_api_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_health(request_options=request_options)
        return _response.data

    async def get_api_api_docs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_api_docs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_api_docs(request_options=request_options)
        return _response.data

    async def get_api_api_docs_json(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_api_docs_json()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_api_docs_json(request_options=request_options)
        return _response.data

    async def get_api_api_docs_swagger(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_api_docs_swagger()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_api_docs_swagger(request_options=request_options)
        return _response.data

    async def get_api_api_docs_redoc(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_api_docs_redoc()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_api_docs_redoc(request_options=request_options)
        return _response.data

    async def get_api_api_docs_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_api_api_docs_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_api_docs_health(request_options=request_options)
        return _response.data

    async def get_agent_id(
        self,
        agent_id: str,
        *,
        project_id: typing.Optional[str] = None,
        role: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        project_id : typing.Optional[str]

        role : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_agent_id(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_agent_id(
            agent_id, project_id=project_id, role=role, request_options=request_options
        )
        return _response.data

    async def post_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_batch()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_batch(request_options=request_options)
        return _response.data

    async def get_project_project_id(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_project_project_id(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_project_id(project_id, request_options=request_options)
        return _response.data

    async def post_batch_assign(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_batch_assign()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_batch_assign(request_options=request_options)
        return _response.data

    async def put_project_id_role(
        self,
        project_id: str,
        role: str,
        *,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        has_custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        has_custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_project_id_role(
                project_id="projectId",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_project_id_role(
            project_id,
            role,
            agent_config_id=agent_config_id,
            custom_tools=custom_tools,
            has_custom_tools=has_custom_tools,
            request_options=request_options,
        )
        return _response.data

    async def delete_project_id_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_project_id_role(
                project_id="projectId",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_id_role(project_id, role, request_options=request_options)
        return _response.data

    async def get_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_configs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_configs(request_options=request_options)
        return _response.data

    async def post_configs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_configs()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_configs(request_options=request_options)
        return _response.data

    async def put_configs_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_configs_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_configs_id(id, request_options=request_options)
        return _response.data

    async def delete_configs_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_configs_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_configs_id(id, request_options=request_options)
        return _response.data

    async def get_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_id(id, request_options=request_options)
        return _response.data

    async def put_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        role: typing.Optional[typing.Any] = OMIT,
        system_prompt: typing.Optional[typing.Any] = OMIT,
        tools: typing.Optional[typing.Any] = OMIT,
        model: typing.Optional[typing.Any] = OMIT,
        max_tokens: typing.Optional[typing.Any] = OMIT,
        temperature: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        role : typing.Optional[typing.Any]

        system_prompt : typing.Optional[typing.Any]

        tools : typing.Optional[typing.Any]

        model : typing.Optional[typing.Any]

        max_tokens : typing.Optional[typing.Any]

        temperature : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_id(
            id,
            name=name,
            role=role,
            system_prompt=system_prompt,
            tools=tools,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            description=description,
            agents=agents,
            request_options=request_options,
        )
        return _response.data

    async def delete_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_id(id, request_options=request_options)
        return _response.data

    async def delete_session(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    async def post_id_spawn(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_id_spawn(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_id_spawn(id, project_id=project_id, request_options=request_options)
        return _response.data

    async def put_id_status(
        self,
        id: str,
        *,
        status: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        status : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_id_status(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_id_status(id, status=status, request_options=request_options)
        return _response.data

    async def post_id_abort(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_id_abort(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_id_abort(id, project_id=project_id, request_options=request_options)
        return _response.data

    async def post_id_clear_session(
        self,
        id: str,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        old_session_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        project_id : typing.Optional[typing.Any]

        old_session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_id_clear_session(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_id_clear_session(
            id, project_id=project_id, old_session_id=old_session_id, request_options=request_options
        )
        return _response.data

    async def get_capabilities(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_capabilities(request_options=request_options)
        return _response.data

    async def post_capabilities(
        self,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : typing.Optional[typing.Any]

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_capabilities(id=id, name=name, request_options=request_options)
        return _response.data

    async def post_execute(
        self,
        *,
        workflow: typing.Optional[typing.Any] = OMIT,
        thread_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        start_new_conversation: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        workflow : typing.Optional[typing.Any]

        thread_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        start_new_conversation : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_execute()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_execute(
            workflow=workflow,
            thread_id=thread_id,
            project_id=project_id,
            start_new_conversation=start_new_conversation,
            request_options=request_options,
        )
        return _response.data

    async def put_capabilities_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_capabilities_id(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_capabilities_id(
            id_path_param, id=id, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def delete_capabilities_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_capabilities_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_capabilities_id(id, request_options=request_options)
        return _response.data

    async def get_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_models(request_options=request_options)
        return _response.data

    async def post_cancel(
        self, *, session_id: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_cancel()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_cancel(session_id=session_id, request_options=request_options)
        return _response.data

    async def get_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_status(request_options=request_options)
        return _response.data

    async def get_conversation_session_id(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_conversation_session_id(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_conversation_session_id(session_id, request_options=request_options)
        return _response.data

    async def get_json(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_json()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_json(request_options=request_options)
        return _response.data

    async def get_swagger(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_swagger()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_swagger(request_options=request_options)
        return _response.data

    async def get_redoc(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_redoc()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_redoc(request_options=request_options)
        return _response.data

    async def get_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_health(request_options=request_options)
        return _response.data

    async def post_launch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_launch()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_launch(request_options=request_options)
        return _response.data

    async def post_test_env(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_test_env()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_test_env(request_options=request_options)
        return _response.data

    async def get_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system(request_options=request_options)
        return _response.data

    async def post_system(
        self,
        *,
        session_id: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        session_id : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_system(
            session_id=session_id, content=content, type=type, request_options=request_options
        )
        return _response.data

    async def put_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_system(request_options=request_options)
        return _response.data

    async def get_master(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_master()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_master(request_options=request_options)
        return _response.data

    async def get_export(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_export()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_export(request_options=request_options)
        return _response.data

    async def post_import(
        self,
        *,
        data: typing.Optional[typing.Any] = OMIT,
        mcp_servers: typing.Optional[typing.Any] = OMIT,
        team: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        data : typing.Optional[typing.Any]

        mcp_servers : typing.Optional[typing.Any]

        team : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_import()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_import(
            data=data, mcp_servers=mcp_servers, team=team, request_options=request_options
        )
        return _response.data

    async def get_checkpointer(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_checkpointer()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_checkpointer(request_options=request_options)
        return _response.data

    async def get_status_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_status_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_status_thread_id(thread_id, request_options=request_options)
        return _response.data

    async def post_status_thread_id(
        self,
        thread_id: str,
        *,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_status_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_status_thread_id(
            thread_id, steps=steps, request_options=request_options
        )
        return _response.data

    async def get_workflows(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflows(request_options=request_options)
        return _response.data

    async def delete_workflows(
        self,
        *,
        thread_ids: typing.Optional[typing.Any] = OMIT,
        days_old: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_ids : typing.Optional[typing.Any]

        days_old : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflows(
            thread_ids=thread_ids, days_old=days_old, request_options=request_options
        )
        return _response.data

    async def get_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_events(request_options=request_options)
        return _response.data

    async def delete_workflows_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_workflows_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflows_thread_id(thread_id, request_options=request_options)
        return _response.data

    async def get_roles_project_id(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_roles_project_id(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_roles_project_id(project_id, request_options=request_options)
        return _response.data

    async def post_async(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_async()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_async(request_options=request_options)
        return _response.data

    async def get_stream_thread_id(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_stream_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stream_thread_id(thread_id, request_options=request_options)
        return _response.data

    async def get_generate(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_generate()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_generate(request_options=request_options)
        return _response.data

    async def get_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_tools()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tools(request_options=request_options)
        return _response.data

    async def get_batch_id_status(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_batch_id_status(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_batch_id_status(batch_id, request_options=request_options)
        return _response.data

    async def post_batch_id_abort(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_batch_id_abort(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_batch_id_abort(batch_id, request_options=request_options)
        return _response.data

    async def post_mention(
        self,
        *,
        message: typing.Optional[typing.Any] = OMIT,
        from_agent_id: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        target_project_id: typing.Optional[typing.Any] = OMIT,
        wait: typing.Optional[typing.Any] = OMIT,
        timeout: typing.Optional[typing.Any] = OMIT,
        format: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        message : typing.Optional[typing.Any]

        from_agent_id : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        target_project_id : typing.Optional[typing.Any]

        wait : typing.Optional[typing.Any]

        timeout : typing.Optional[typing.Any]

        format : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_mention()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_mention(
            message=message,
            from_agent_id=from_agent_id,
            project_id=project_id,
            target_project_id=target_project_id,
            wait=wait,
            timeout=timeout,
            format=format,
            request_options=request_options,
        )
        return _response.data

    async def delete_sessions_project_id_agent_id(
        self, project_id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_sessions_project_id_agent_id(
                project_id="projectId",
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_sessions_project_id_agent_id(
            project_id, agent_id, request_options=request_options
        )
        return _response.data

    async def post_abort(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        agent_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        agent_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_abort()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_abort(
            project_id=project_id, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    async def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config(request_options=request_options)
        return _response.data

    async def put_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_config(request_options=request_options)
        return _response.data

    async def post_reset(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_reset()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_reset(request_options=request_options)
        return _response.data

    async def post_test(
        self,
        *,
        text: typing.Optional[typing.Any] = OMIT,
        context: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        text : typing.Optional[typing.Any]

        context : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_test()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_test(text=text, context=context, request_options=request_options)
        return _response.data

    async def get_search(
        self, *, tags: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tags : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_search(tags=tags, request_options=request_options)
        return _response.data

    async def post_servers(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        command: typing.Optional[typing.Any] = OMIT,
        args: typing.Optional[typing.Any] = OMIT,
        env: typing.Optional[typing.Any] = OMIT,
        enabled: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        command : typing.Optional[typing.Any]

        args : typing.Optional[typing.Any]

        env : typing.Optional[typing.Any]

        enabled : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_servers()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_servers(
            name=name, command=command, args=args, env=env, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def put_servers_id(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_servers_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_servers_id(id, name=name, request_options=request_options)
        return _response.data

    async def delete_servers_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_servers_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_servers_id(id, request_options=request_options)
        return _response.data

    async def get_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_hooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hooks(project_path=project_path, request_options=request_options)
        return _response.data

    async def put_hooks(
        self,
        *,
        project_path: typing.Optional[str] = None,
        location: typing.Optional[typing.Any] = OMIT,
        hooks: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        location : typing.Optional[typing.Any]

        hooks : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_hooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_hooks(
            project_path=project_path, location=location, hooks=hooks, request_options=request_options
        )
        return _response.data

    async def get_mcp_servers(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_mcp_servers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mcp_servers(request_options=request_options)
        return _response.data

    async def get_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_teams(request_options=request_options)
        return _response.data

    async def post_teams(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        agents: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        agents : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_teams(
            name=name, description=description, agents=agents, request_options=request_options
        )
        return _response.data

    async def get_playground_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_playground_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_playground_defaults(request_options=request_options)
        return _response.data

    async def get_playground(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_playground()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_playground(request_options=request_options)
        return _response.data

    async def put_playground(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_playground()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_playground(settings=settings, request_options=request_options)
        return _response.data

    async def get_all_hooks(
        self, *, project_path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_all_hooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_hooks(project_path=project_path, request_options=request_options)
        return _response.data

    async def get_claude_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_claude_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_claude_defaults(request_options=request_options)
        return _response.data

    async def put_claude_defaults(
        self, *, settings: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        settings : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_claude_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_claude_defaults(settings=settings, request_options=request_options)
        return _response.data

    async def get_telemetry(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_telemetry()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_telemetry(request_options=request_options)
        return _response.data

    async def put_telemetry(
        self,
        *,
        enable_telemetry: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        enable_telemetry : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_telemetry()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_telemetry(
            enable_telemetry=enable_telemetry, request_options=request_options
        )
        return _response.data

    async def get_claude_instructions(
        self,
        *,
        project_path: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_path : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_claude_instructions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_claude_instructions(
            project_path=project_path, scope=scope, request_options=request_options
        )
        return _response.data

    async def put_claude_instructions(
        self,
        *,
        scope: typing.Optional[typing.Any] = OMIT,
        content: typing.Optional[typing.Any] = OMIT,
        project_path: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        scope : typing.Optional[typing.Any]

        content : typing.Optional[typing.Any]

        project_path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_claude_instructions()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_claude_instructions(
            scope=scope, content=content, project_path=project_path, request_options=request_options
        )
        return _response.data

    async def get_namespaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_namespaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_namespaces(request_options=request_options)
        return _response.data

    async def get_items(
        self,
        *,
        namespace: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : typing.Optional[str]

        search : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_items()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_items(
            namespace=namespace, search=search, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_item_namespace_key(
                namespace="namespace",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_namespace_key(namespace, key, request_options=request_options)
        return _response.data

    async def post_item_namespace_key(
        self,
        namespace: str,
        key: str,
        *,
        value: typing.Optional[typing.Any] = OMIT,
        type: typing.Optional[typing.Any] = OMIT,
        encrypt: typing.Optional[typing.Any] = OMIT,
        ttl: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        value : typing.Optional[typing.Any]

        type : typing.Optional[typing.Any]

        encrypt : typing.Optional[typing.Any]

        ttl : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_item_namespace_key(
                namespace="namespace",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_item_namespace_key(
            namespace, key, value=value, type=type, encrypt=encrypt, ttl=ttl, request_options=request_options
        )
        return _response.data

    async def delete_item_namespace_key(
        self, namespace: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        namespace : str

        key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_item_namespace_key(
                namespace="namespace",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_item_namespace_key(namespace, key, request_options=request_options)
        return _response.data

    async def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats(request_options=request_options)
        return _response.data

    async def post_vacuum(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_vacuum()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_vacuum(request_options=request_options)
        return _response.data

    async def post_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_backup(request_options=request_options)
        return _response.data

    async def post_initialize(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_initialize()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_initialize(request_options=request_options)
        return _response.data

    async def post_id_agents(
        self,
        id: str,
        *,
        role: typing.Optional[typing.Any] = OMIT,
        agent_config_id: typing.Optional[typing.Any] = OMIT,
        custom_tools: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : typing.Optional[typing.Any]

        agent_config_id : typing.Optional[typing.Any]

        custom_tools : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_id_agents(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_id_agents(
            id, role=role, agent_config_id=agent_config_id, custom_tools=custom_tools, request_options=request_options
        )
        return _response.data

    async def delete_id_agents_role(
        self, id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_id_agents_role(
                id="id",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_id_agents_role(id, role, request_options=request_options)
        return _response.data

    async def get_id_agents_short_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_id_agents_short_ids(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_id_agents_short_ids(id, request_options=request_options)
        return _response.data

    async def post_id_team_template(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_id_team_template(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_id_team_template(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def get_id_sessions(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_id_sessions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_id_sessions(id, request_options=request_options)
        return _response.data

    async def get_id_agents_agent_id_session(
        self, id: str, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_id_agents_agent_id_session(
                id="id",
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_id_agents_agent_id_session(id, agent_id, request_options=request_options)
        return _response.data

    async def get_id_sessions_session_id_messages(
        self,
        id: str,
        session_id: str,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_id_sessions_session_id_messages(
                id="id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_id_sessions_session_id_messages(
            id, session_id, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def delete_id_sessions_session_id(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_id_sessions_session_id(
                id="id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_id_sessions_session_id(
            id, session_id, request_options=request_options
        )
        return _response.data

    async def get_id_sessions_session_id_export(
        self, id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_id_sessions_session_id_export(
                id="id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_id_sessions_session_id_export(
            id, session_id, request_options=request_options
        )
        return _response.data

    async def get_process_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_process_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_process_stats(request_options=request_options)
        return _response.data

    async def post_detect_command(
        self, *, command: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        command : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_detect_command()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_detect_command(command=command, request_options=request_options)
        return _response.data

    async def post_check_path(
        self, *, path: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        path : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_check_path()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_check_path(path=path, request_options=request_options)
        return _response.data

    async def post_id_clone(
        self,
        id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        id : str

        name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_id_clone(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_id_clone(id, name=name, request_options=request_options)
        return _response.data

    async def get_presets(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_presets(request_options=request_options)
        return _response.data

    async def get_agents_agent_id(
        self, agent_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_agents_agent_id(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_agents_agent_id(agent_id, request_options=request_options)
        return _response.data

    async def put_agents_agent_id(
        self,
        agent_id: str,
        *,
        permissions: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        permissions : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_agents_agent_id(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_agents_agent_id(
            agent_id, permissions=permissions, request_options=request_options
        )
        return _response.data

    async def post_agents_agent_id_preset(
        self,
        agent_id: str,
        *,
        preset_name: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        agent_id : str

        preset_name : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_agents_agent_id_preset(
                agent_id="agentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_agents_agent_id_preset(
            agent_id, preset_name=preset_name, request_options=request_options
        )
        return _response.data

    async def get_projects_project_id_agents_role(
        self, project_id: str, role: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        role : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_projects_project_id_agents_role(
                project_id="projectId",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects_project_id_agents_role(
            project_id, role, request_options=request_options
        )
        return _response.data

    async def post_validate(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        metadata: typing.Optional[typing.Any] = OMIT,
        steps: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        metadata : typing.Optional[typing.Any]

        steps : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_validate()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_validate(
            name=name, metadata=metadata, steps=steps, request_options=request_options
        )
        return _response.data

    async def get_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_permissions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_permissions(request_options=request_options)
        return _response.data

    async def get_check_tool_name(
        self, tool_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tool_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_check_tool_name(
                tool_name="toolName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_check_tool_name(tool_name, request_options=request_options)
        return _response.data

    async def get_thread_id(
        self,
        thread_id: str,
        *,
        consolidate_loops: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        consolidate_loops : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thread_id(
            thread_id, consolidate_loops=consolidate_loops, request_options=request_options
        )
        return _response.data

    async def post_executed_thread_id(
        self,
        thread_id: str,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        description: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        thread_id : str

        name : typing.Optional[typing.Any]

        description : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_executed_thread_id(
                thread_id="threadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_executed_thread_id(
            thread_id, name=name, description=description, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def post_executed_bulk(
        self,
        *,
        project_id: typing.Optional[typing.Any] = OMIT,
        thread_ids: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[typing.Any]

        thread_ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_executed_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_executed_bulk(
            project_id=project_id, thread_ids=thread_ids, request_options=request_options
        )
        return _response.data

    async def get_executed_available(
        self, *, project_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        project_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_executed_available()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_executed_available(
            project_id=project_id, request_options=request_options
        )
        return _response.data

    async def get_saved_search(
        self, *, tags: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        tags : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_saved_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_saved_search(tags=tags, request_options=request_options)
        return _response.data

    async def get_saved_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_saved_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_saved_health(request_options=request_options)
        return _response.data

    async def post_saved(
        self,
        *,
        name: typing.Optional[typing.Any] = OMIT,
        definition: typing.Optional[typing.Any] = OMIT,
        scope: typing.Optional[typing.Any] = OMIT,
        project_id: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : typing.Optional[typing.Any]

        definition : typing.Optional[typing.Any]

        scope : typing.Optional[typing.Any]

        project_id : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_saved()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_saved(
            name=name, definition=definition, scope=scope, project_id=project_id, request_options=request_options
        )
        return _response.data

    async def get_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_saved_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_saved_id(id, request_options=request_options)
        return _response.data

    async def put_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_saved_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_saved_id(id, request_options=request_options)
        return _response.data

    async def delete_saved_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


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

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_saved_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_saved_id(id, request_options=request_options)
        return _response.data

    async def post_saved_bulk(
        self, *, workflows: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        workflows : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_saved_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_saved_bulk(workflows=workflows, request_options=request_options)
        return _response.data

    async def delete_saved_bulk(
        self, *, ids: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_saved_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_saved_bulk(ids=ids, request_options=request_options)
        return _response.data

    async def post_bulk(
        self, *, workflows: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        workflows : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_bulk(workflows=workflows, request_options=request_options)
        return _response.data

    async def delete_bulk(
        self, *, ids: typing.Optional[typing.Any] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        ids : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_bulk()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_bulk(ids=ids, request_options=request_options)
        return _response.data

    async def get_project_id(
        self,
        project_id: str,
        *,
        include_agents: typing.Optional[str] = None,
        include_roles: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        project_id : str

        include_agents : typing.Optional[str]

        include_roles : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_project_id(
                project_id="projectId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_id(
            project_id, include_agents=include_agents, include_roles=include_roles, request_options=request_options
        )
        return _response.data

    async def post_refresh(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_refresh()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_refresh(request_options=request_options)
        return _response.data

    @property
    def workflow_execution(self):
        if self._workflow_execution is None:
            from .workflow_execution.client import AsyncWorkflowExecutionClient

            self._workflow_execution = AsyncWorkflowExecutionClient(client_wrapper=self._client_wrapper)
        return self._workflow_execution

    @property
    def workflow_management(self):
        if self._workflow_management is None:
            from .workflow_management.client import AsyncWorkflowManagementClient

            self._workflow_management = AsyncWorkflowManagementClient(client_wrapper=self._client_wrapper)
        return self._workflow_management


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
