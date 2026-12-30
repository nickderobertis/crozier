

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.app_info import AppInfo
from .types.artifact_version import ArtifactVersion
from .types.content import Content
from .types.create_session_request import CreateSessionRequest
from .types.event_output import EventOutput
from .types.list_apps_list_apps_get_response import ListAppsListAppsGetResponse
from .types.part import Part
from .types.session import Session


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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

    def health_health_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.health_health_get()
        """
        _response = self._raw_client.health_health_get(request_options=request_options)
        return _response.data

    def version_version_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.version_version_get()
        """
        _response = self._raw_client.version_version_get(request_options=request_options)
        return _response.data

    def finalize_agent_identity_credentials_agent_identity_finalize_post(
        self,
        *,
        connector_name: str,
        user_id: str,
        user_id_validation_state: str,
        consent_nonce: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        connector_name : str

        user_id : str

        user_id_validation_state : str

        consent_nonce : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.finalize_agent_identity_credentials_agent_identity_finalize_post(
            connector_name="connectorName",
            user_id="userId",
            user_id_validation_state="userIdValidationState",
            consent_nonce="consentNonce",
        )
        """
        _response = self._raw_client.finalize_agent_identity_credentials_agent_identity_finalize_post(
            connector_name=connector_name,
            user_id=user_id,
            user_id_validation_state=user_id_validation_state,
            consent_nonce=consent_nonce,
            request_options=request_options,
        )
        return _response.data

    def list_apps_list_apps_get(
        self, *, detailed: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAppsListAppsGetResponse:
        """
        Parameters
        ----------
        detailed : typing.Optional[bool]
            Return detailed app information

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAppsListAppsGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_apps_list_apps_get()
        """
        _response = self._raw_client.list_apps_list_apps_get(detailed=detailed, request_options=request_options)
        return _response.data

    def get_adk_app_info_apps_app_name_app_info_get(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppInfo:
        """
        Returns the detailed info for a given ADK app.

        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_adk_app_info_apps_app_name_app_info_get(
            app_name="app_name",
        )
        """
        _response = self._raw_client.get_adk_app_info_apps_app_name_app_info_get(
            app_name, request_options=request_options
        )
        return _response.data

    def get_session_apps_app_name_users_user_id_sessions_session_id_get(
        self, app_name: str, user_id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Session:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_session_apps_app_name_users_user_id_sessions_session_id_get(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
        )
        """
        _response = self._raw_client.get_session_apps_app_name_users_user_id_sessions_session_id_get(
            app_name, user_id, session_id, request_options=request_options
        )
        return _response.data

    def create_session_with_id_apps_app_name_users_user_id_sessions_session_id_post(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_session_with_id_apps_app_name_users_user_id_sessions_session_id_post(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_session_with_id_apps_app_name_users_user_id_sessions_session_id_post(
            app_name, user_id, session_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_session_apps_app_name_users_user_id_sessions_session_id_delete(
        self, app_name: str, user_id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_session_apps_app_name_users_user_id_sessions_session_id_delete(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
        )
        """
        _response = self._raw_client.delete_session_apps_app_name_users_user_id_sessions_session_id_delete(
            app_name, user_id, session_id, request_options=request_options
        )
        return _response.data

    def update_session_apps_app_name_users_user_id_sessions_session_id_patch(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        *,
        state_delta: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Updates session state without running the agent.

        Args:
            app_name: The name of the application.
            user_id: The ID of the user.
            session_id: The ID of the session to update.
            req: The patch request containing state changes.

        Returns:
            The updated session.

        Raises:
            HTTPException: If the session is not found.

        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        state_delta : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.update_session_apps_app_name_users_user_id_sessions_session_id_patch(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            state_delta={"key": "value"},
        )
        """
        _response = self._raw_client.update_session_apps_app_name_users_user_id_sessions_session_id_patch(
            app_name, user_id, session_id, state_delta=state_delta, request_options=request_options
        )
        return _response.data

    def list_sessions_apps_app_name_users_user_id_sessions_get(
        self, app_name: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Session]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Session]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_sessions_apps_app_name_users_user_id_sessions_get(
            app_name="app_name",
            user_id="user_id",
        )
        """
        _response = self._raw_client.list_sessions_apps_app_name_users_user_id_sessions_get(
            app_name, user_id, request_options=request_options
        )
        return _response.data

    def create_session_apps_app_name_users_user_id_sessions_post(
        self,
        app_name: str,
        user_id: str,
        *,
        request: typing.Optional[CreateSessionRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        request : typing.Optional[CreateSessionRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        from fern import CreateSessionRequest, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.create_session_apps_app_name_users_user_id_sessions_post(
            app_name="app_name",
            user_id="user_id",
            request=CreateSessionRequest(),
        )
        """
        _response = self._raw_client.create_session_apps_app_name_users_user_id_sessions_post(
            app_name, user_id, request=request, request_options=request_options
        )
        return _response.data

    def get_artifact_version_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_metadata_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        version_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArtifactVersion:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactVersion
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.get_artifact_version_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_metadata_get(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            artifact_name="artifact_name",
            version_id="version_id",
        )
        """
        _response = self._raw_client.get_artifact_version_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_metadata_get(
            app_name, user_id, session_id, artifact_name, version_id, request_options=request_options
        )
        return _response.data

    def list_artifact_versions_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_metadata_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ArtifactVersion]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ArtifactVersion]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_artifact_versions_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_metadata_get(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            artifact_name="artifact_name",
        )
        """
        _response = self._raw_client.list_artifact_versions_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_metadata_get(
            app_name, user_id, session_id, artifact_name, request_options=request_options
        )
        return _response.data

    def list_artifact_names_apps_app_name_users_user_id_sessions_session_id_artifacts_get(
        self, app_name: str, user_id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_artifact_names_apps_app_name_users_user_id_sessions_session_id_artifacts_get(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
        )
        """
        _response = self._raw_client.list_artifact_names_apps_app_name_users_user_id_sessions_session_id_artifacts_get(
            app_name, user_id, session_id, request_options=request_options
        )
        return _response.data

    def save_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_post(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        *,
        filename: str,
        artifact: Part,
        custom_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArtifactVersion:
        """
        Request payload for saving a new artifact.

        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        filename : str
            Artifact filename.

        artifact : Part
            Artifact payload encoded as google.genai.types.Part.

        custom_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Optional metadata to associate with the artifact version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactVersion
            Successful Response

        Examples
        --------
        from fern import FernApi, Part

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.save_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_post(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            filename="filename",
            artifact=Part(),
        )
        """
        _response = self._raw_client.save_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_post(
            app_name,
            user_id,
            session_id,
            filename=filename,
            artifact=artifact,
            custom_metadata=custom_metadata,
            request_options=request_options,
        )
        return _response.data

    def load_artifact_version_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        version_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Part]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Part]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.load_artifact_version_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_get(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            artifact_name="artifact_name",
            version_id="version_id",
        )
        """
        _response = self._raw_client.load_artifact_version_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_get(
            app_name, user_id, session_id, artifact_name, version_id, request_options=request_options
        )
        return _response.data

    def list_artifact_versions_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[int]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[int]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.list_artifact_versions_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_get(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            artifact_name="artifact_name",
        )
        """
        _response = self._raw_client.list_artifact_versions_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_get(
            app_name, user_id, session_id, artifact_name, request_options=request_options
        )
        return _response.data

    def load_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        version: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Part]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Part]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.load_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_get(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            artifact_name="artifact_name",
        )
        """
        _response = (
            self._raw_client.load_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_get(
                app_name, user_id, session_id, artifact_name, version=version, request_options=request_options
            )
        )
        return _response.data

    def delete_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_delete(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.delete_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_delete(
            app_name="app_name",
            user_id="user_id",
            session_id="session_id",
            artifact_name="artifact_name",
        )
        """
        _response = self._raw_client.delete_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_delete(
            app_name, user_id, session_id, artifact_name, request_options=request_options
        )
        return _response.data

    def patch_memory_apps_app_name_users_user_id_memory_patch(
        self, app_name: str, user_id: str, *, session_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Adds all events from a given session to the memory service.

        Args:
            app_name: The name of the application.
            user_id: The ID of the user.
            update_memory_request: The memory request for the update

        Raises:
            HTTPException: If the memory service is not configured or the request
            is invalid.

        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.patch_memory_apps_app_name_users_user_id_memory_patch(
            app_name="app_name",
            user_id="user_id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.patch_memory_apps_app_name_users_user_id_memory_patch(
            app_name, user_id, session_id=session_id, request_options=request_options
        )
        return _response.data

    def run_agent_run_post(
        self,
        *,
        user_id: str,
        session_id: str,
        app_name: typing.Optional[str] = OMIT,
        new_message: typing.Optional[Content] = OMIT,
        streaming: typing.Optional[bool] = OMIT,
        state_delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        function_call_event_id: typing.Optional[str] = OMIT,
        invocation_id: typing.Optional[str] = OMIT,
        custom_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[EventOutput]:
        """
        Parameters
        ----------
        user_id : str

        session_id : str

        app_name : typing.Optional[str]

        new_message : typing.Optional[Content]

        streaming : typing.Optional[bool]

        state_delta : typing.Optional[typing.Dict[str, typing.Any]]

        function_call_event_id : typing.Optional[str]

        invocation_id : typing.Optional[str]

        custom_metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EventOutput]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_agent_run_post(
            user_id="userId",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.run_agent_run_post(
            user_id=user_id,
            session_id=session_id,
            app_name=app_name,
            new_message=new_message,
            streaming=streaming,
            state_delta=state_delta,
            function_call_event_id=function_call_event_id,
            invocation_id=invocation_id,
            custom_metadata=custom_metadata,
            request_options=request_options,
        )
        return _response.data

    def run_agent_sse_run_sse_post(
        self,
        *,
        user_id: str,
        session_id: str,
        app_name: typing.Optional[str] = OMIT,
        new_message: typing.Optional[Content] = OMIT,
        streaming: typing.Optional[bool] = OMIT,
        state_delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        function_call_event_id: typing.Optional[str] = OMIT,
        invocation_id: typing.Optional[str] = OMIT,
        custom_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        user_id : str

        session_id : str

        app_name : typing.Optional[str]

        new_message : typing.Optional[Content]

        streaming : typing.Optional[bool]

        state_delta : typing.Optional[typing.Dict[str, typing.Any]]

        function_call_event_id : typing.Optional[str]

        invocation_id : typing.Optional[str]

        custom_metadata : typing.Optional[typing.Dict[str, typing.Any]]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_agent_sse_run_sse_post(
            user_id="userId",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.run_agent_sse_run_sse_post(
            user_id=user_id,
            session_id=session_id,
            app_name=app_name,
            new_message=new_message,
            streaming=streaming,
            state_delta=state_delta,
            function_call_event_id=function_call_event_id,
            invocation_id=invocation_id,
            custom_metadata=custom_metadata,
            request_options=request_options,
        )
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
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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

    async def health_health_get(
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.health_health_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.health_health_get(request_options=request_options)
        return _response.data

    async def version_version_get(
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.version_version_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.version_version_get(request_options=request_options)
        return _response.data

    async def finalize_agent_identity_credentials_agent_identity_finalize_post(
        self,
        *,
        connector_name: str,
        user_id: str,
        user_id_validation_state: str,
        consent_nonce: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        connector_name : str

        user_id : str

        user_id_validation_state : str

        consent_nonce : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.finalize_agent_identity_credentials_agent_identity_finalize_post(
                connector_name="connectorName",
                user_id="userId",
                user_id_validation_state="userIdValidationState",
                consent_nonce="consentNonce",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.finalize_agent_identity_credentials_agent_identity_finalize_post(
            connector_name=connector_name,
            user_id=user_id,
            user_id_validation_state=user_id_validation_state,
            consent_nonce=consent_nonce,
            request_options=request_options,
        )
        return _response.data

    async def list_apps_list_apps_get(
        self, *, detailed: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAppsListAppsGetResponse:
        """
        Parameters
        ----------
        detailed : typing.Optional[bool]
            Return detailed app information

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAppsListAppsGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_apps_list_apps_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_apps_list_apps_get(detailed=detailed, request_options=request_options)
        return _response.data

    async def get_adk_app_info_apps_app_name_app_info_get(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppInfo:
        """
        Returns the detailed info for a given ADK app.

        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_adk_app_info_apps_app_name_app_info_get(
                app_name="app_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_adk_app_info_apps_app_name_app_info_get(
            app_name, request_options=request_options
        )
        return _response.data

    async def get_session_apps_app_name_users_user_id_sessions_session_id_get(
        self, app_name: str, user_id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Session:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_session_apps_app_name_users_user_id_sessions_session_id_get(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_apps_app_name_users_user_id_sessions_session_id_get(
            app_name, user_id, session_id, request_options=request_options
        )
        return _response.data

    async def create_session_with_id_apps_app_name_users_user_id_sessions_session_id_post(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        request : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_session_with_id_apps_app_name_users_user_id_sessions_session_id_post(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session_with_id_apps_app_name_users_user_id_sessions_session_id_post(
            app_name, user_id, session_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_session_apps_app_name_users_user_id_sessions_session_id_delete(
        self, app_name: str, user_id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_session_apps_app_name_users_user_id_sessions_session_id_delete(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session_apps_app_name_users_user_id_sessions_session_id_delete(
            app_name, user_id, session_id, request_options=request_options
        )
        return _response.data

    async def update_session_apps_app_name_users_user_id_sessions_session_id_patch(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        *,
        state_delta: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Updates session state without running the agent.

        Args:
            app_name: The name of the application.
            user_id: The ID of the user.
            session_id: The ID of the session to update.
            req: The patch request containing state changes.

        Returns:
            The updated session.

        Raises:
            HTTPException: If the session is not found.

        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        state_delta : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.update_session_apps_app_name_users_user_id_sessions_session_id_patch(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                state_delta={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_session_apps_app_name_users_user_id_sessions_session_id_patch(
            app_name, user_id, session_id, state_delta=state_delta, request_options=request_options
        )
        return _response.data

    async def list_sessions_apps_app_name_users_user_id_sessions_get(
        self, app_name: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Session]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Session]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_sessions_apps_app_name_users_user_id_sessions_get(
                app_name="app_name",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sessions_apps_app_name_users_user_id_sessions_get(
            app_name, user_id, request_options=request_options
        )
        return _response.data

    async def create_session_apps_app_name_users_user_id_sessions_post(
        self,
        app_name: str,
        user_id: str,
        *,
        request: typing.Optional[CreateSessionRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        request : typing.Optional[CreateSessionRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateSessionRequest

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.create_session_apps_app_name_users_user_id_sessions_post(
                app_name="app_name",
                user_id="user_id",
                request=CreateSessionRequest(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session_apps_app_name_users_user_id_sessions_post(
            app_name, user_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_artifact_version_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_metadata_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        version_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArtifactVersion:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactVersion
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.get_artifact_version_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_metadata_get(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                artifact_name="artifact_name",
                version_id="version_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_artifact_version_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_metadata_get(
            app_name, user_id, session_id, artifact_name, version_id, request_options=request_options
        )
        return _response.data

    async def list_artifact_versions_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_metadata_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ArtifactVersion]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ArtifactVersion]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_artifact_versions_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_metadata_get(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                artifact_name="artifact_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_artifact_versions_metadata_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_metadata_get(
            app_name, user_id, session_id, artifact_name, request_options=request_options
        )
        return _response.data

    async def list_artifact_names_apps_app_name_users_user_id_sessions_session_id_artifacts_get(
        self, app_name: str, user_id: str, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_artifact_names_apps_app_name_users_user_id_sessions_session_id_artifacts_get(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.list_artifact_names_apps_app_name_users_user_id_sessions_session_id_artifacts_get(
                app_name, user_id, session_id, request_options=request_options
            )
        )
        return _response.data

    async def save_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_post(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        *,
        filename: str,
        artifact: Part,
        custom_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArtifactVersion:
        """
        Request payload for saving a new artifact.

        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        filename : str
            Artifact filename.

        artifact : Part
            Artifact payload encoded as google.genai.types.Part.

        custom_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Optional metadata to associate with the artifact version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArtifactVersion
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Part

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.save_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_post(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                filename="filename",
                artifact=Part(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_post(
            app_name,
            user_id,
            session_id,
            filename=filename,
            artifact=artifact,
            custom_metadata=custom_metadata,
            request_options=request_options,
        )
        return _response.data

    async def load_artifact_version_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        version_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Part]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Part]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.load_artifact_version_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_get(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                artifact_name="artifact_name",
                version_id="version_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.load_artifact_version_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_version_id_get(
            app_name, user_id, session_id, artifact_name, version_id, request_options=request_options
        )
        return _response.data

    async def list_artifact_versions_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[int]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[int]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.list_artifact_versions_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_get(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                artifact_name="artifact_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_artifact_versions_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_versions_get(
            app_name, user_id, session_id, artifact_name, request_options=request_options
        )
        return _response.data

    async def load_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_get(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        version: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Part]:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

        version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Part]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.load_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_get(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                artifact_name="artifact_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.load_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_get(
            app_name, user_id, session_id, artifact_name, version=version, request_options=request_options
        )
        return _response.data

    async def delete_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_delete(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
        artifact_name: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

        artifact_name : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delete_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_delete(
                app_name="app_name",
                user_id="user_id",
                session_id="session_id",
                artifact_name="artifact_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_artifact_apps_app_name_users_user_id_sessions_session_id_artifacts_artifact_name_delete(
            app_name, user_id, session_id, artifact_name, request_options=request_options
        )
        return _response.data

    async def patch_memory_apps_app_name_users_user_id_memory_patch(
        self, app_name: str, user_id: str, *, session_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Adds all events from a given session to the memory service.

        Args:
            app_name: The name of the application.
            user_id: The ID of the user.
            update_memory_request: The memory request for the update

        Raises:
            HTTPException: If the memory service is not configured or the request
            is invalid.

        Parameters
        ----------
        app_name : str

        user_id : str

        session_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.patch_memory_apps_app_name_users_user_id_memory_patch(
                app_name="app_name",
                user_id="user_id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_memory_apps_app_name_users_user_id_memory_patch(
            app_name, user_id, session_id=session_id, request_options=request_options
        )
        return _response.data

    async def run_agent_run_post(
        self,
        *,
        user_id: str,
        session_id: str,
        app_name: typing.Optional[str] = OMIT,
        new_message: typing.Optional[Content] = OMIT,
        streaming: typing.Optional[bool] = OMIT,
        state_delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        function_call_event_id: typing.Optional[str] = OMIT,
        invocation_id: typing.Optional[str] = OMIT,
        custom_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[EventOutput]:
        """
        Parameters
        ----------
        user_id : str

        session_id : str

        app_name : typing.Optional[str]

        new_message : typing.Optional[Content]

        streaming : typing.Optional[bool]

        state_delta : typing.Optional[typing.Dict[str, typing.Any]]

        function_call_event_id : typing.Optional[str]

        invocation_id : typing.Optional[str]

        custom_metadata : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EventOutput]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_agent_run_post(
                user_id="userId",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_agent_run_post(
            user_id=user_id,
            session_id=session_id,
            app_name=app_name,
            new_message=new_message,
            streaming=streaming,
            state_delta=state_delta,
            function_call_event_id=function_call_event_id,
            invocation_id=invocation_id,
            custom_metadata=custom_metadata,
            request_options=request_options,
        )
        return _response.data

    async def run_agent_sse_run_sse_post(
        self,
        *,
        user_id: str,
        session_id: str,
        app_name: typing.Optional[str] = OMIT,
        new_message: typing.Optional[Content] = OMIT,
        streaming: typing.Optional[bool] = OMIT,
        state_delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        function_call_event_id: typing.Optional[str] = OMIT,
        invocation_id: typing.Optional[str] = OMIT,
        custom_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        user_id : str

        session_id : str

        app_name : typing.Optional[str]

        new_message : typing.Optional[Content]

        streaming : typing.Optional[bool]

        state_delta : typing.Optional[typing.Dict[str, typing.Any]]

        function_call_event_id : typing.Optional[str]

        invocation_id : typing.Optional[str]

        custom_metadata : typing.Optional[typing.Dict[str, typing.Any]]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_agent_sse_run_sse_post(
                user_id="userId",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_agent_sse_run_sse_post(
            user_id=user_id,
            session_id=session_id,
            app_name=app_name,
            new_message=new_message,
            streaming=streaming,
            state_delta=state_delta,
            function_call_event_id=function_call_event_id,
            invocation_id=invocation_id,
            custom_metadata=custom_metadata,
            request_options=request_options,
        )
        return _response.data
