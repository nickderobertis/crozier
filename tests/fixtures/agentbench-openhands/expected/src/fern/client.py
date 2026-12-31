

import typing

import httpx
from . import core
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.branch import Branch
from .types.conversation_info import ConversationInfo
from .types.conversation_info_result_set import ConversationInfoResultSet
from .types.conversation_response import ConversationResponse
from .types.conversation_trigger import ConversationTrigger
from .types.create_microagent import CreateMicroagent
from .types.get_custom_secrets import GetCustomSecrets
from .types.get_settings_model import GetSettingsModel
from .types.mcp_config import McpConfig
from .types.microagent_content_response import MicroagentContentResponse
from .types.microagent_response import MicroagentResponse
from .types.post_upload_files_model import PostUploadFilesModel
from .types.provider_token import ProviderToken
from .types.provider_type import ProviderType
from .types.repository import Repository
from .types.suggested_task import SuggestedTask
from .types.user import User
from .types.user_secrets_input import UserSecretsInput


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



    api_key : str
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

    client = FernApi(
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
            api_key=api_key,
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

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get_litellm_models_api_options_models_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        List model identifiers available on this server based on configured providers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_litellm_models_api_options_models_get()
        """
        _response = self._raw_client.get_litellm_models_api_options_models_get(request_options=request_options)
        return _response.data

    def get_agents_api_options_agents_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        List available agent types supported by this server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_agents_api_options_agents_get()
        """
        _response = self._raw_client.get_agents_api_options_agents_get(request_options=request_options)
        return _response.data

    def get_security_analyzers_api_options_security_analyzers_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        List supported security analyzers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_security_analyzers_api_options_security_analyzers_get()
        """
        _response = self._raw_client.get_security_analyzers_api_options_security_analyzers_get(
            request_options=request_options
        )
        return _response.data

    def get_config_api_options_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get current config.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_config_api_options_config_get()
        """
        _response = self._raw_client.get_config_api_options_config_get(request_options=request_options)
        return _response.data

    def list_files_api_conversations_conversation_id_list_files_get(
        self,
        conversation_id: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        List workspace files visible to the conversation runtime. Applies .gitignore and internal ignore rules.

        Parameters
        ----------
        conversation_id : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.list_files_api_conversations_conversation_id_list_files_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.list_files_api_conversations_conversation_id_list_files_get(
            conversation_id, path=path, request_options=request_options
        )
        return _response.data

    def select_file_api_conversations_conversation_id_select_file_get(
        self, conversation_id: str, *, file: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Return the content of the given file from the conversation workspace.

        Parameters
        ----------
        conversation_id : str

        file : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            File content returned as JSON

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.select_file_api_conversations_conversation_id_select_file_get(
            conversation_id="conversation_id",
            file="file",
        )
        """
        _response = self._raw_client.select_file_api_conversations_conversation_id_select_file_get(
            conversation_id, file=file, request_options=request_options
        )
        return _response.data

    def zip_current_workspace_api_conversations_conversation_id_zip_directory_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Return a ZIP archive of the current conversation workspace.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Zipped workspace returned as FileResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.zip_current_workspace_api_conversations_conversation_id_zip_directory_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.zip_current_workspace_api_conversations_conversation_id_zip_directory_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    def git_changes_api_conversations_conversation_id_git_changes_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, str]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.git_changes_api_conversations_conversation_id_git_changes_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.git_changes_api_conversations_conversation_id_git_changes_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    def git_diff_api_conversations_conversation_id_git_diff_get(
        self, conversation_id: str, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        conversation_id : str

        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.git_diff_api_conversations_conversation_id_git_diff_get(
            conversation_id="conversation_id",
            path="path",
        )
        """
        _response = self._raw_client.git_diff_api_conversations_conversation_id_git_diff_get(
            conversation_id, path=path, request_options=request_options
        )
        return _response.data

    def upload_files_api_conversations_conversation_id_upload_files_post(
        self,
        conversation_id: str,
        *,
        files: typing.List[core.File],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostUploadFilesModel:
        """
        Parameters
        ----------
        conversation_id : str

        files : typing.List[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostUploadFilesModel
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.upload_files_api_conversations_conversation_id_upload_files_post(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.upload_files_api_conversations_conversation_id_upload_files_post(
            conversation_id, files=files, request_options=request_options
        )
        return _response.data

    def submit_feedback_api_conversations_conversation_id_submit_feedback_post(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Submit user feedback.

        This function stores the provided feedback data.

        To submit feedback:

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.submit_feedback_api_conversations_conversation_id_submit_feedback_post(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.submit_feedback_api_conversations_conversation_id_submit_feedback_post(
            conversation_id, request_options=request_options
        )
        return _response.data

    def get_remote_runtime_config_api_conversations_conversation_id_config_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Retrieve the runtime configuration.

        Currently, this is the session ID and runtime ID (if available).

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_remote_runtime_config_api_conversations_conversation_id_config_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.get_remote_runtime_config_api_conversations_conversation_id_config_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    def search_events_api_conversations_conversation_id_events_get(
        self,
        conversation_id: str,
        *,
        start_id: typing.Optional[int] = None,
        end_id: typing.Optional[int] = None,
        reverse: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Search through the event stream with filtering and pagination.

        Parameters
        ----------
        conversation_id : str

        start_id : typing.Optional[int]

        end_id : typing.Optional[int]

        reverse : typing.Optional[bool]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.search_events_api_conversations_conversation_id_events_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.search_events_api_conversations_conversation_id_events_get(
            conversation_id,
            start_id=start_id,
            end_id=end_id,
            reverse=reverse,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def add_event_api_conversations_conversation_id_events_post(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.add_event_api_conversations_conversation_id_events_post(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.add_event_api_conversations_conversation_id_events_post(
            conversation_id, request_options=request_options
        )
        return _response.data

    def get_microagents_api_conversations_conversation_id_microagents_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get all microagents associated with the conversation.

        This endpoint returns all repository and knowledge microagents that are loaded for the conversation.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_microagents_api_conversations_conversation_id_microagents_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.get_microagents_api_conversations_conversation_id_microagents_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    def search_conversations_api_conversations_get(
        self,
        *,
        page_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        selected_repository: typing.Optional[str] = None,
        conversation_trigger: typing.Optional[ConversationTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationInfoResultSet:
        """
        Parameters
        ----------
        page_id : typing.Optional[str]

        limit : typing.Optional[int]

        selected_repository : typing.Optional[str]

        conversation_trigger : typing.Optional[ConversationTrigger]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationInfoResultSet
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.search_conversations_api_conversations_get()
        """
        _response = self._raw_client.search_conversations_api_conversations_get(
            page_id=page_id,
            limit=limit,
            selected_repository=selected_repository,
            conversation_trigger=conversation_trigger,
            request_options=request_options,
        )
        return _response.data

    def new_conversation_api_conversations_post(
        self,
        *,
        repository: typing.Optional[str] = OMIT,
        git_provider: typing.Optional[ProviderType] = OMIT,
        selected_branch: typing.Optional[str] = OMIT,
        initial_user_msg: typing.Optional[str] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        replay_json: typing.Optional[str] = OMIT,
        suggested_task: typing.Optional[SuggestedTask] = OMIT,
        create_microagent: typing.Optional[CreateMicroagent] = OMIT,
        conversation_instructions: typing.Optional[str] = OMIT,
        mcp_config: typing.Optional[McpConfig] = OMIT,
        conversation_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationResponse:
        """
        Initialize a new session or join an existing one.

        After successful initialization, the client should connect to the WebSocket
        using the returned conversation ID.

        Parameters
        ----------
        repository : typing.Optional[str]

        git_provider : typing.Optional[ProviderType]

        selected_branch : typing.Optional[str]

        initial_user_msg : typing.Optional[str]

        image_urls : typing.Optional[typing.Sequence[str]]

        replay_json : typing.Optional[str]

        suggested_task : typing.Optional[SuggestedTask]

        create_microagent : typing.Optional[CreateMicroagent]

        conversation_instructions : typing.Optional[str]

        mcp_config : typing.Optional[McpConfig]

        conversation_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.new_conversation_api_conversations_post()
        """
        _response = self._raw_client.new_conversation_api_conversations_post(
            repository=repository,
            git_provider=git_provider,
            selected_branch=selected_branch,
            initial_user_msg=initial_user_msg,
            image_urls=image_urls,
            replay_json=replay_json,
            suggested_task=suggested_task,
            create_microagent=create_microagent,
            conversation_instructions=conversation_instructions,
            mcp_config=mcp_config,
            conversation_id=conversation_id,
            request_options=request_options,
        )
        return _response.data

    def get_conversation_api_conversations_conversation_id_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[ConversationInfo]:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[ConversationInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_conversation_api_conversations_conversation_id_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.get_conversation_api_conversations_conversation_id_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    def delete_conversation_api_conversations_conversation_id_delete(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.delete_conversation_api_conversations_conversation_id_delete(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.delete_conversation_api_conversations_conversation_id_delete(
            conversation_id, request_options=request_options
        )
        return _response.data

    def update_conversation_api_conversations_conversation_id_patch(
        self, conversation_id: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Update conversation metadata.

        This endpoint allows updating conversation details like title.
        Only the conversation owner can update the conversation.

        Parameters
        ----------
        conversation_id : str

        title : str
            New conversation title

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.update_conversation_api_conversations_conversation_id_patch(
            conversation_id="conversation_id",
            title="title",
        )
        """
        _response = self._raw_client.update_conversation_api_conversations_conversation_id_patch(
            conversation_id, title=title, request_options=request_options
        )
        return _response.data

    def get_prompt_api_conversations_conversation_id_remember_prompt_get(
        self, conversation_id: str, *, event_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        conversation_id : str

        event_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_prompt_api_conversations_conversation_id_remember_prompt_get(
            conversation_id="conversation_id",
            event_id=1,
        )
        """
        _response = self._raw_client.get_prompt_api_conversations_conversation_id_remember_prompt_get(
            conversation_id, event_id=event_id, request_options=request_options
        )
        return _response.data

    def start_conversation_api_conversations_conversation_id_start_post(
        self,
        conversation_id: str,
        *,
        providers_set: typing.Optional[typing.Sequence[ProviderType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationResponse:
        """
        Start an agent loop for a conversation.

        This endpoint calls the conversation_manager's maybe_start_agent_loop method
        to start a conversation. If the conversation is already running, it will
        return the existing agent loop info.

        Parameters
        ----------
        conversation_id : str

        providers_set : typing.Optional[typing.Sequence[ProviderType]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.start_conversation_api_conversations_conversation_id_start_post(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.start_conversation_api_conversations_conversation_id_start_post(
            conversation_id, providers_set=providers_set, request_options=request_options
        )
        return _response.data

    def stop_conversation_api_conversations_conversation_id_stop_post(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConversationResponse:
        """
        Stop an agent loop for a conversation.

        This endpoint calls the conversation_manager's close_session method
        to stop a conversation.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stop_conversation_api_conversations_conversation_id_stop_post(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.stop_conversation_api_conversations_conversation_id_stop_post(
            conversation_id, request_options=request_options
        )
        return _response.data

    def load_settings_api_settings_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSettingsModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSettingsModel
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.load_settings_api_settings_get()
        """
        _response = self._raw_client.load_settings_api_settings_get(request_options=request_options)
        return _response.data

    def store_settings_api_settings_post(
        self,
        *,
        language: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        max_iterations: typing.Optional[int] = OMIT,
        security_analyzer: typing.Optional[str] = OMIT,
        confirmation_mode: typing.Optional[bool] = OMIT,
        llm_model: typing.Optional[str] = OMIT,
        llm_api_key: typing.Optional[str] = OMIT,
        llm_base_url: typing.Optional[str] = OMIT,
        remote_runtime_resource_factor: typing.Optional[int] = OMIT,
        secrets_store: typing.Optional[UserSecretsInput] = OMIT,
        enable_default_condenser: typing.Optional[bool] = OMIT,
        enable_sound_notifications: typing.Optional[bool] = OMIT,
        enable_proactive_conversation_starters: typing.Optional[bool] = OMIT,
        enable_solvability_analysis: typing.Optional[bool] = OMIT,
        user_consents_to_analytics: typing.Optional[bool] = OMIT,
        sandbox_base_container_image: typing.Optional[str] = OMIT,
        sandbox_runtime_container_image: typing.Optional[str] = OMIT,
        mcp_config: typing.Optional[McpConfig] = OMIT,
        search_api_key: typing.Optional[str] = OMIT,
        sandbox_api_key: typing.Optional[str] = OMIT,
        max_budget_per_task: typing.Optional[float] = OMIT,
        email: typing.Optional[str] = OMIT,
        email_verified: typing.Optional[bool] = OMIT,
        git_user_name: typing.Optional[str] = OMIT,
        git_user_email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        language : typing.Optional[str]

        agent : typing.Optional[str]

        max_iterations : typing.Optional[int]

        security_analyzer : typing.Optional[str]

        confirmation_mode : typing.Optional[bool]

        llm_model : typing.Optional[str]

        llm_api_key : typing.Optional[str]

        llm_base_url : typing.Optional[str]

        remote_runtime_resource_factor : typing.Optional[int]

        secrets_store : typing.Optional[UserSecretsInput]

        enable_default_condenser : typing.Optional[bool]

        enable_sound_notifications : typing.Optional[bool]

        enable_proactive_conversation_starters : typing.Optional[bool]

        enable_solvability_analysis : typing.Optional[bool]

        user_consents_to_analytics : typing.Optional[bool]

        sandbox_base_container_image : typing.Optional[str]

        sandbox_runtime_container_image : typing.Optional[str]

        mcp_config : typing.Optional[McpConfig]

        search_api_key : typing.Optional[str]

        sandbox_api_key : typing.Optional[str]

        max_budget_per_task : typing.Optional[float]

        email : typing.Optional[str]

        email_verified : typing.Optional[bool]

        git_user_name : typing.Optional[str]

        git_user_email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Settings stored successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.store_settings_api_settings_post()
        """
        _response = self._raw_client.store_settings_api_settings_post(
            language=language,
            agent=agent,
            max_iterations=max_iterations,
            security_analyzer=security_analyzer,
            confirmation_mode=confirmation_mode,
            llm_model=llm_model,
            llm_api_key=llm_api_key,
            llm_base_url=llm_base_url,
            remote_runtime_resource_factor=remote_runtime_resource_factor,
            secrets_store=secrets_store,
            enable_default_condenser=enable_default_condenser,
            enable_sound_notifications=enable_sound_notifications,
            enable_proactive_conversation_starters=enable_proactive_conversation_starters,
            enable_solvability_analysis=enable_solvability_analysis,
            user_consents_to_analytics=user_consents_to_analytics,
            sandbox_base_container_image=sandbox_base_container_image,
            sandbox_runtime_container_image=sandbox_runtime_container_image,
            mcp_config=mcp_config,
            search_api_key=search_api_key,
            sandbox_api_key=sandbox_api_key,
            max_budget_per_task=max_budget_per_task,
            email=email,
            email_verified=email_verified,
            git_user_name=git_user_name,
            git_user_email=git_user_email,
            request_options=request_options,
        )
        return _response.data

    def reset_settings_api_reset_settings_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Resets user settings. (Deprecated)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.reset_settings_api_reset_settings_post()
        """
        _response = self._raw_client.reset_settings_api_reset_settings_post(request_options=request_options)
        return _response.data

    def store_provider_tokens_api_add_git_providers_post(
        self,
        *,
        mcp_config: typing.Optional[McpConfig] = OMIT,
        provider_tokens: typing.Optional[typing.Dict[str, ProviderToken]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        mcp_config : typing.Optional[McpConfig]

        provider_tokens : typing.Optional[typing.Dict[str, ProviderToken]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.store_provider_tokens_api_add_git_providers_post()
        """
        _response = self._raw_client.store_provider_tokens_api_add_git_providers_post(
            mcp_config=mcp_config, provider_tokens=provider_tokens, request_options=request_options
        )
        return _response.data

    def unset_provider_tokens_api_unset_provider_tokens_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.unset_provider_tokens_api_unset_provider_tokens_post()
        """
        _response = self._raw_client.unset_provider_tokens_api_unset_provider_tokens_post(
            request_options=request_options
        )
        return _response.data

    def load_custom_secrets_names_api_secrets_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCustomSecrets:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomSecrets
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.load_custom_secrets_names_api_secrets_get()
        """
        _response = self._raw_client.load_custom_secrets_names_api_secrets_get(request_options=request_options)
        return _response.data

    def create_custom_secret_api_secrets_post(
        self,
        *,
        name: str,
        value: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        name : str

        value : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.create_custom_secret_api_secrets_post(
            name="name",
            value="value",
        )
        """
        _response = self._raw_client.create_custom_secret_api_secrets_post(
            name=name, value=value, description=description, request_options=request_options
        )
        return _response.data

    def update_custom_secret_api_secrets_secret_id_put(
        self,
        secret_id: str,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        secret_id : str

        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.update_custom_secret_api_secrets_secret_id_put(
            secret_id="secret_id",
            name="name",
        )
        """
        _response = self._raw_client.update_custom_secret_api_secrets_secret_id_put(
            secret_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def delete_custom_secret_api_secrets_secret_id_delete(
        self, secret_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        secret_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.delete_custom_secret_api_secrets_secret_id_delete(
            secret_id="secret_id",
        )
        """
        _response = self._raw_client.delete_custom_secret_api_secrets_secret_id_delete(
            secret_id, request_options=request_options
        )
        return _response.data

    def get_user_installations_api_user_installations_get(
        self, *, provider: ProviderType, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        provider : ProviderType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi, ProviderType

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_user_installations_api_user_installations_get(
            provider=ProviderType.GITHUB,
        )
        """
        _response = self._raw_client.get_user_installations_api_user_installations_get(
            provider=provider, request_options=request_options
        )
        return _response.data

    def get_user_repositories_api_user_repositories_get(
        self,
        *,
        sort: typing.Optional[str] = None,
        selected_provider: typing.Optional[ProviderType] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        installation_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Repository]:
        """
        Parameters
        ----------
        sort : typing.Optional[str]

        selected_provider : typing.Optional[ProviderType]

        page : typing.Optional[int]

        per_page : typing.Optional[int]

        installation_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Repository]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_user_repositories_api_user_repositories_get()
        """
        _response = self._raw_client.get_user_repositories_api_user_repositories_get(
            sort=sort,
            selected_provider=selected_provider,
            page=page,
            per_page=per_page,
            installation_id=installation_id,
            request_options=request_options,
        )
        return _response.data

    def get_user_api_user_info_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_user_api_user_info_get()
        """
        _response = self._raw_client.get_user_api_user_info_get(request_options=request_options)
        return _response.data

    def search_repositories_api_user_search_repositories_get(
        self,
        *,
        query: str,
        per_page: typing.Optional[int] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        selected_provider: typing.Optional[ProviderType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Repository]:
        """
        Parameters
        ----------
        query : str

        per_page : typing.Optional[int]

        sort : typing.Optional[str]

        order : typing.Optional[str]

        selected_provider : typing.Optional[ProviderType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Repository]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.search_repositories_api_user_search_repositories_get(
            query="query",
        )
        """
        _response = self._raw_client.search_repositories_api_user_search_repositories_get(
            query=query,
            per_page=per_page,
            sort=sort,
            order=order,
            selected_provider=selected_provider,
            request_options=request_options,
        )
        return _response.data

    def get_suggested_tasks_api_user_suggested_tasks_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SuggestedTask]:
        """
        Get suggested tasks for the authenticated user across their most recently pushed repositories.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SuggestedTask]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_suggested_tasks_api_user_suggested_tasks_get()
        """
        _response = self._raw_client.get_suggested_tasks_api_user_suggested_tasks_get(request_options=request_options)
        return _response.data

    def get_repository_branches_api_user_repository_branches_get(
        self, *, repository: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Branch]:
        """
        Get branches for a repository.

        Parameters
        ----------
        repository : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Branch]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_repository_branches_api_user_repository_branches_get(
            repository="repository",
        )
        """
        _response = self._raw_client.get_repository_branches_api_user_repository_branches_get(
            repository=repository, request_options=request_options
        )
        return _response.data

    def get_repository_microagents_api_user_repository_repository_name_microagents_get(
        self, repository_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MicroagentResponse]:
        """
        Scan the microagents directory of a repository and return the list of microagents.

        The microagents directory location depends on the git provider and actual repository name:
        - If git provider is not GitLab and actual repository name is ".openhands": scans "microagents" folder
        - If git provider is GitLab and actual repository name is "openhands-config": scans "microagents" folder
        - Otherwise: scans ".openhands/microagents" folder

        Parameters
        ----------
        repository_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MicroagentResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_repository_microagents_api_user_repository_repository_name_microagents_get(
            repository_name="repository_name",
        )
        """
        _response = self._raw_client.get_repository_microagents_api_user_repository_repository_name_microagents_get(
            repository_name, request_options=request_options
        )
        return _response.data

    def get_repository_microagent_content_api_user_repository_repository_name_microagents_content_get(
        self, repository_name: str, *, file_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroagentContentResponse:
        """
        Fetch the content of a specific microagent file from a repository.

        Parameters
        ----------
        repository_name : str

        file_path : str
            Path to the microagent file within the repository

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroagentContentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_repository_microagent_content_api_user_repository_repository_name_microagents_content_get(
            repository_name="repository_name",
            file_path="file_path",
        )
        """
        _response = self._raw_client.get_repository_microagent_content_api_user_repository_repository_name_microagents_content_get(
            repository_name, file_path=file_path, request_options=request_options
        )
        return _response.data

    def get_trajectory_api_conversations_conversation_id_trajectory_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get trajectory.

        This function retrieves the current trajectory and returns it.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.get_trajectory_api_conversations_conversation_id_trajectory_get(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.get_trajectory_api_conversations_conversation_id_trajectory_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    def alive_alive_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.alive_alive_get()
        """
        _response = self._raw_client.alive_alive_get(request_options=request_options)
        return _response.data

    def health_health_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.health_health_get()
        """
        _response = self._raw_client.health_health_get(request_options=request_options)
        return _response.data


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



    api_key : str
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

    client = AsyncFernApi(
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
            api_key=api_key,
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

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get_litellm_models_api_options_models_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        List model identifiers available on this server based on configured providers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_litellm_models_api_options_models_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_litellm_models_api_options_models_get(request_options=request_options)
        return _response.data

    async def get_agents_api_options_agents_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        List available agent types supported by this server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_agents_api_options_agents_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_agents_api_options_agents_get(request_options=request_options)
        return _response.data

    async def get_security_analyzers_api_options_security_analyzers_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        List supported security analyzers.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_security_analyzers_api_options_security_analyzers_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_security_analyzers_api_options_security_analyzers_get(
            request_options=request_options
        )
        return _response.data

    async def get_config_api_options_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get current config.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_config_api_options_config_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_api_options_config_get(request_options=request_options)
        return _response.data

    async def list_files_api_conversations_conversation_id_list_files_get(
        self,
        conversation_id: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        List workspace files visible to the conversation runtime. Applies .gitignore and internal ignore rules.

        Parameters
        ----------
        conversation_id : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.list_files_api_conversations_conversation_id_list_files_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_files_api_conversations_conversation_id_list_files_get(
            conversation_id, path=path, request_options=request_options
        )
        return _response.data

    async def select_file_api_conversations_conversation_id_select_file_get(
        self, conversation_id: str, *, file: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Return the content of the given file from the conversation workspace.

        Parameters
        ----------
        conversation_id : str

        file : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            File content returned as JSON

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.select_file_api_conversations_conversation_id_select_file_get(
                conversation_id="conversation_id",
                file="file",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.select_file_api_conversations_conversation_id_select_file_get(
            conversation_id, file=file, request_options=request_options
        )
        return _response.data

    async def zip_current_workspace_api_conversations_conversation_id_zip_directory_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Return a ZIP archive of the current conversation workspace.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Zipped workspace returned as FileResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.zip_current_workspace_api_conversations_conversation_id_zip_directory_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.zip_current_workspace_api_conversations_conversation_id_zip_directory_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def git_changes_api_conversations_conversation_id_git_changes_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, str]]:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, str]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.git_changes_api_conversations_conversation_id_git_changes_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.git_changes_api_conversations_conversation_id_git_changes_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def git_diff_api_conversations_conversation_id_git_diff_get(
        self, conversation_id: str, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        conversation_id : str

        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.git_diff_api_conversations_conversation_id_git_diff_get(
                conversation_id="conversation_id",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.git_diff_api_conversations_conversation_id_git_diff_get(
            conversation_id, path=path, request_options=request_options
        )
        return _response.data

    async def upload_files_api_conversations_conversation_id_upload_files_post(
        self,
        conversation_id: str,
        *,
        files: typing.List[core.File],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostUploadFilesModel:
        """
        Parameters
        ----------
        conversation_id : str

        files : typing.List[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostUploadFilesModel
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.upload_files_api_conversations_conversation_id_upload_files_post(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_files_api_conversations_conversation_id_upload_files_post(
            conversation_id, files=files, request_options=request_options
        )
        return _response.data

    async def submit_feedback_api_conversations_conversation_id_submit_feedback_post(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Submit user feedback.

        This function stores the provided feedback data.

        To submit feedback:

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.submit_feedback_api_conversations_conversation_id_submit_feedback_post(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_feedback_api_conversations_conversation_id_submit_feedback_post(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def get_remote_runtime_config_api_conversations_conversation_id_config_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Retrieve the runtime configuration.

        Currently, this is the session ID and runtime ID (if available).

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_remote_runtime_config_api_conversations_conversation_id_config_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_remote_runtime_config_api_conversations_conversation_id_config_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def search_events_api_conversations_conversation_id_events_get(
        self,
        conversation_id: str,
        *,
        start_id: typing.Optional[int] = None,
        end_id: typing.Optional[int] = None,
        reverse: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Search through the event stream with filtering and pagination.

        Parameters
        ----------
        conversation_id : str

        start_id : typing.Optional[int]

        end_id : typing.Optional[int]

        reverse : typing.Optional[bool]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.search_events_api_conversations_conversation_id_events_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_events_api_conversations_conversation_id_events_get(
            conversation_id,
            start_id=start_id,
            end_id=end_id,
            reverse=reverse,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def add_event_api_conversations_conversation_id_events_post(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.add_event_api_conversations_conversation_id_events_post(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_event_api_conversations_conversation_id_events_post(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def get_microagents_api_conversations_conversation_id_microagents_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get all microagents associated with the conversation.

        This endpoint returns all repository and knowledge microagents that are loaded for the conversation.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_microagents_api_conversations_conversation_id_microagents_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microagents_api_conversations_conversation_id_microagents_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def search_conversations_api_conversations_get(
        self,
        *,
        page_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        selected_repository: typing.Optional[str] = None,
        conversation_trigger: typing.Optional[ConversationTrigger] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationInfoResultSet:
        """
        Parameters
        ----------
        page_id : typing.Optional[str]

        limit : typing.Optional[int]

        selected_repository : typing.Optional[str]

        conversation_trigger : typing.Optional[ConversationTrigger]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationInfoResultSet
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.search_conversations_api_conversations_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_conversations_api_conversations_get(
            page_id=page_id,
            limit=limit,
            selected_repository=selected_repository,
            conversation_trigger=conversation_trigger,
            request_options=request_options,
        )
        return _response.data

    async def new_conversation_api_conversations_post(
        self,
        *,
        repository: typing.Optional[str] = OMIT,
        git_provider: typing.Optional[ProviderType] = OMIT,
        selected_branch: typing.Optional[str] = OMIT,
        initial_user_msg: typing.Optional[str] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        replay_json: typing.Optional[str] = OMIT,
        suggested_task: typing.Optional[SuggestedTask] = OMIT,
        create_microagent: typing.Optional[CreateMicroagent] = OMIT,
        conversation_instructions: typing.Optional[str] = OMIT,
        mcp_config: typing.Optional[McpConfig] = OMIT,
        conversation_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationResponse:
        """
        Initialize a new session or join an existing one.

        After successful initialization, the client should connect to the WebSocket
        using the returned conversation ID.

        Parameters
        ----------
        repository : typing.Optional[str]

        git_provider : typing.Optional[ProviderType]

        selected_branch : typing.Optional[str]

        initial_user_msg : typing.Optional[str]

        image_urls : typing.Optional[typing.Sequence[str]]

        replay_json : typing.Optional[str]

        suggested_task : typing.Optional[SuggestedTask]

        create_microagent : typing.Optional[CreateMicroagent]

        conversation_instructions : typing.Optional[str]

        mcp_config : typing.Optional[McpConfig]

        conversation_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.new_conversation_api_conversations_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.new_conversation_api_conversations_post(
            repository=repository,
            git_provider=git_provider,
            selected_branch=selected_branch,
            initial_user_msg=initial_user_msg,
            image_urls=image_urls,
            replay_json=replay_json,
            suggested_task=suggested_task,
            create_microagent=create_microagent,
            conversation_instructions=conversation_instructions,
            mcp_config=mcp_config,
            conversation_id=conversation_id,
            request_options=request_options,
        )
        return _response.data

    async def get_conversation_api_conversations_conversation_id_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[ConversationInfo]:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[ConversationInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_conversation_api_conversations_conversation_id_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_conversation_api_conversations_conversation_id_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def delete_conversation_api_conversations_conversation_id_delete(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.delete_conversation_api_conversations_conversation_id_delete(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_conversation_api_conversations_conversation_id_delete(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def update_conversation_api_conversations_conversation_id_patch(
        self, conversation_id: str, *, title: str, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Update conversation metadata.

        This endpoint allows updating conversation details like title.
        Only the conversation owner can update the conversation.

        Parameters
        ----------
        conversation_id : str

        title : str
            New conversation title

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.update_conversation_api_conversations_conversation_id_patch(
                conversation_id="conversation_id",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_conversation_api_conversations_conversation_id_patch(
            conversation_id, title=title, request_options=request_options
        )
        return _response.data

    async def get_prompt_api_conversations_conversation_id_remember_prompt_get(
        self, conversation_id: str, *, event_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        conversation_id : str

        event_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_prompt_api_conversations_conversation_id_remember_prompt_get(
                conversation_id="conversation_id",
                event_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_prompt_api_conversations_conversation_id_remember_prompt_get(
            conversation_id, event_id=event_id, request_options=request_options
        )
        return _response.data

    async def start_conversation_api_conversations_conversation_id_start_post(
        self,
        conversation_id: str,
        *,
        providers_set: typing.Optional[typing.Sequence[ProviderType]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversationResponse:
        """
        Start an agent loop for a conversation.

        This endpoint calls the conversation_manager's maybe_start_agent_loop method
        to start a conversation. If the conversation is already running, it will
        return the existing agent loop info.

        Parameters
        ----------
        conversation_id : str

        providers_set : typing.Optional[typing.Sequence[ProviderType]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.start_conversation_api_conversations_conversation_id_start_post(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_conversation_api_conversations_conversation_id_start_post(
            conversation_id, providers_set=providers_set, request_options=request_options
        )
        return _response.data

    async def stop_conversation_api_conversations_conversation_id_stop_post(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConversationResponse:
        """
        Stop an agent loop for a conversation.

        This endpoint calls the conversation_manager's close_session method
        to stop a conversation.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stop_conversation_api_conversations_conversation_id_stop_post(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_conversation_api_conversations_conversation_id_stop_post(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def load_settings_api_settings_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSettingsModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSettingsModel
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.load_settings_api_settings_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.load_settings_api_settings_get(request_options=request_options)
        return _response.data

    async def store_settings_api_settings_post(
        self,
        *,
        language: typing.Optional[str] = OMIT,
        agent: typing.Optional[str] = OMIT,
        max_iterations: typing.Optional[int] = OMIT,
        security_analyzer: typing.Optional[str] = OMIT,
        confirmation_mode: typing.Optional[bool] = OMIT,
        llm_model: typing.Optional[str] = OMIT,
        llm_api_key: typing.Optional[str] = OMIT,
        llm_base_url: typing.Optional[str] = OMIT,
        remote_runtime_resource_factor: typing.Optional[int] = OMIT,
        secrets_store: typing.Optional[UserSecretsInput] = OMIT,
        enable_default_condenser: typing.Optional[bool] = OMIT,
        enable_sound_notifications: typing.Optional[bool] = OMIT,
        enable_proactive_conversation_starters: typing.Optional[bool] = OMIT,
        enable_solvability_analysis: typing.Optional[bool] = OMIT,
        user_consents_to_analytics: typing.Optional[bool] = OMIT,
        sandbox_base_container_image: typing.Optional[str] = OMIT,
        sandbox_runtime_container_image: typing.Optional[str] = OMIT,
        mcp_config: typing.Optional[McpConfig] = OMIT,
        search_api_key: typing.Optional[str] = OMIT,
        sandbox_api_key: typing.Optional[str] = OMIT,
        max_budget_per_task: typing.Optional[float] = OMIT,
        email: typing.Optional[str] = OMIT,
        email_verified: typing.Optional[bool] = OMIT,
        git_user_name: typing.Optional[str] = OMIT,
        git_user_email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        language : typing.Optional[str]

        agent : typing.Optional[str]

        max_iterations : typing.Optional[int]

        security_analyzer : typing.Optional[str]

        confirmation_mode : typing.Optional[bool]

        llm_model : typing.Optional[str]

        llm_api_key : typing.Optional[str]

        llm_base_url : typing.Optional[str]

        remote_runtime_resource_factor : typing.Optional[int]

        secrets_store : typing.Optional[UserSecretsInput]

        enable_default_condenser : typing.Optional[bool]

        enable_sound_notifications : typing.Optional[bool]

        enable_proactive_conversation_starters : typing.Optional[bool]

        enable_solvability_analysis : typing.Optional[bool]

        user_consents_to_analytics : typing.Optional[bool]

        sandbox_base_container_image : typing.Optional[str]

        sandbox_runtime_container_image : typing.Optional[str]

        mcp_config : typing.Optional[McpConfig]

        search_api_key : typing.Optional[str]

        sandbox_api_key : typing.Optional[str]

        max_budget_per_task : typing.Optional[float]

        email : typing.Optional[str]

        email_verified : typing.Optional[bool]

        git_user_name : typing.Optional[str]

        git_user_email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Settings stored successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.store_settings_api_settings_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.store_settings_api_settings_post(
            language=language,
            agent=agent,
            max_iterations=max_iterations,
            security_analyzer=security_analyzer,
            confirmation_mode=confirmation_mode,
            llm_model=llm_model,
            llm_api_key=llm_api_key,
            llm_base_url=llm_base_url,
            remote_runtime_resource_factor=remote_runtime_resource_factor,
            secrets_store=secrets_store,
            enable_default_condenser=enable_default_condenser,
            enable_sound_notifications=enable_sound_notifications,
            enable_proactive_conversation_starters=enable_proactive_conversation_starters,
            enable_solvability_analysis=enable_solvability_analysis,
            user_consents_to_analytics=user_consents_to_analytics,
            sandbox_base_container_image=sandbox_base_container_image,
            sandbox_runtime_container_image=sandbox_runtime_container_image,
            mcp_config=mcp_config,
            search_api_key=search_api_key,
            sandbox_api_key=sandbox_api_key,
            max_budget_per_task=max_budget_per_task,
            email=email,
            email_verified=email_verified,
            git_user_name=git_user_name,
            git_user_email=git_user_email,
            request_options=request_options,
        )
        return _response.data

    async def reset_settings_api_reset_settings_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Resets user settings. (Deprecated)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.reset_settings_api_reset_settings_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_settings_api_reset_settings_post(request_options=request_options)
        return _response.data

    async def store_provider_tokens_api_add_git_providers_post(
        self,
        *,
        mcp_config: typing.Optional[McpConfig] = OMIT,
        provider_tokens: typing.Optional[typing.Dict[str, ProviderToken]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        mcp_config : typing.Optional[McpConfig]

        provider_tokens : typing.Optional[typing.Dict[str, ProviderToken]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.store_provider_tokens_api_add_git_providers_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.store_provider_tokens_api_add_git_providers_post(
            mcp_config=mcp_config, provider_tokens=provider_tokens, request_options=request_options
        )
        return _response.data

    async def unset_provider_tokens_api_unset_provider_tokens_post(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.unset_provider_tokens_api_unset_provider_tokens_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_provider_tokens_api_unset_provider_tokens_post(
            request_options=request_options
        )
        return _response.data

    async def load_custom_secrets_names_api_secrets_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCustomSecrets:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomSecrets
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.load_custom_secrets_names_api_secrets_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.load_custom_secrets_names_api_secrets_get(request_options=request_options)
        return _response.data

    async def create_custom_secret_api_secrets_post(
        self,
        *,
        name: str,
        value: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        name : str

        value : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.create_custom_secret_api_secrets_post(
                name="name",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_custom_secret_api_secrets_post(
            name=name, value=value, description=description, request_options=request_options
        )
        return _response.data

    async def update_custom_secret_api_secrets_secret_id_put(
        self,
        secret_id: str,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        secret_id : str

        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.update_custom_secret_api_secrets_secret_id_put(
                secret_id="secret_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_custom_secret_api_secrets_secret_id_put(
            secret_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def delete_custom_secret_api_secrets_secret_id_delete(
        self, secret_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        secret_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.delete_custom_secret_api_secrets_secret_id_delete(
                secret_id="secret_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_custom_secret_api_secrets_secret_id_delete(
            secret_id, request_options=request_options
        )
        return _response.data

    async def get_user_installations_api_user_installations_get(
        self, *, provider: ProviderType, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        provider : ProviderType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ProviderType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_user_installations_api_user_installations_get(
                provider=ProviderType.GITHUB,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_installations_api_user_installations_get(
            provider=provider, request_options=request_options
        )
        return _response.data

    async def get_user_repositories_api_user_repositories_get(
        self,
        *,
        sort: typing.Optional[str] = None,
        selected_provider: typing.Optional[ProviderType] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        installation_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Repository]:
        """
        Parameters
        ----------
        sort : typing.Optional[str]

        selected_provider : typing.Optional[ProviderType]

        page : typing.Optional[int]

        per_page : typing.Optional[int]

        installation_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Repository]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_user_repositories_api_user_repositories_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_repositories_api_user_repositories_get(
            sort=sort,
            selected_provider=selected_provider,
            page=page,
            per_page=per_page,
            installation_id=installation_id,
            request_options=request_options,
        )
        return _response.data

    async def get_user_api_user_info_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_user_api_user_info_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_api_user_info_get(request_options=request_options)
        return _response.data

    async def search_repositories_api_user_search_repositories_get(
        self,
        *,
        query: str,
        per_page: typing.Optional[int] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        selected_provider: typing.Optional[ProviderType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Repository]:
        """
        Parameters
        ----------
        query : str

        per_page : typing.Optional[int]

        sort : typing.Optional[str]

        order : typing.Optional[str]

        selected_provider : typing.Optional[ProviderType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Repository]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.search_repositories_api_user_search_repositories_get(
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_repositories_api_user_search_repositories_get(
            query=query,
            per_page=per_page,
            sort=sort,
            order=order,
            selected_provider=selected_provider,
            request_options=request_options,
        )
        return _response.data

    async def get_suggested_tasks_api_user_suggested_tasks_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SuggestedTask]:
        """
        Get suggested tasks for the authenticated user across their most recently pushed repositories.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SuggestedTask]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_suggested_tasks_api_user_suggested_tasks_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_suggested_tasks_api_user_suggested_tasks_get(
            request_options=request_options
        )
        return _response.data

    async def get_repository_branches_api_user_repository_branches_get(
        self, *, repository: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Branch]:
        """
        Get branches for a repository.

        Parameters
        ----------
        repository : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Branch]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_repository_branches_api_user_repository_branches_get(
                repository="repository",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_repository_branches_api_user_repository_branches_get(
            repository=repository, request_options=request_options
        )
        return _response.data

    async def get_repository_microagents_api_user_repository_repository_name_microagents_get(
        self, repository_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MicroagentResponse]:
        """
        Scan the microagents directory of a repository and return the list of microagents.

        The microagents directory location depends on the git provider and actual repository name:
        - If git provider is not GitLab and actual repository name is ".openhands": scans "microagents" folder
        - If git provider is GitLab and actual repository name is "openhands-config": scans "microagents" folder
        - Otherwise: scans ".openhands/microagents" folder

        Parameters
        ----------
        repository_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MicroagentResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_repository_microagents_api_user_repository_repository_name_microagents_get(
                repository_name="repository_name",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.get_repository_microagents_api_user_repository_repository_name_microagents_get(
                repository_name, request_options=request_options
            )
        )
        return _response.data

    async def get_repository_microagent_content_api_user_repository_repository_name_microagents_content_get(
        self, repository_name: str, *, file_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroagentContentResponse:
        """
        Fetch the content of a specific microagent file from a repository.

        Parameters
        ----------
        repository_name : str

        file_path : str
            Path to the microagent file within the repository

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroagentContentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_repository_microagent_content_api_user_repository_repository_name_microagents_content_get(
                repository_name="repository_name",
                file_path="file_path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_repository_microagent_content_api_user_repository_repository_name_microagents_content_get(
            repository_name, file_path=file_path, request_options=request_options
        )
        return _response.data

    async def get_trajectory_api_conversations_conversation_id_trajectory_get(
        self, conversation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get trajectory.

        This function retrieves the current trajectory and returns it.

        Parameters
        ----------
        conversation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_trajectory_api_conversations_conversation_id_trajectory_get(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_trajectory_api_conversations_conversation_id_trajectory_get(
            conversation_id, request_options=request_options
        )
        return _response.data

    async def alive_alive_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.alive_alive_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.alive_alive_get(request_options=request_options)
        return _response.data

    async def health_health_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.health_health_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.health_health_get(request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
