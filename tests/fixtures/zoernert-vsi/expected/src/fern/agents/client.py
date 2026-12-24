

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAgentsClient, RawAgentsClient
from .types.delete_agents_sessions_session_id_response import DeleteAgentsSessionsSessionIdResponse
from .types.get_agents_artifacts_artifact_id_download_request_format import (
    GetAgentsArtifactsArtifactIdDownloadRequestFormat,
)
from .types.get_agents_artifacts_artifact_id_response import GetAgentsArtifactsArtifactIdResponse
from .types.get_agents_sessions_request_status import GetAgentsSessionsRequestStatus
from .types.get_agents_sessions_response import GetAgentsSessionsResponse
from .types.get_agents_sessions_session_id_artifacts_request_type import GetAgentsSessionsSessionIdArtifactsRequestType
from .types.get_agents_sessions_session_id_artifacts_response import GetAgentsSessionsSessionIdArtifactsResponse
from .types.get_agents_sessions_session_id_progress_response import GetAgentsSessionsSessionIdProgressResponse
from .types.get_agents_sessions_session_id_response import GetAgentsSessionsSessionIdResponse
from .types.get_agents_sessions_session_id_status_response import GetAgentsSessionsSessionIdStatusResponse
from .types.post_agents_sessions_response import PostAgentsSessionsResponse
from .types.post_agents_sessions_session_id_agents_pause_response import PostAgentsSessionsSessionIdAgentsPauseResponse
from .types.post_agents_sessions_session_id_agents_start_response import PostAgentsSessionsSessionIdAgentsStartResponse
from .types.post_agents_sessions_session_id_agents_stop_response import PostAgentsSessionsSessionIdAgentsStopResponse
from .types.post_agents_sessions_session_id_feedback_response import PostAgentsSessionsSessionIdFeedbackResponse
from .types.put_agents_sessions_session_id_response import PutAgentsSessionsSessionIdResponse


OMIT = typing.cast(typing.Any, ...)


class AgentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAgentsClient
        """
        return self._raw_client

    def list_users_research_sessions(
        self,
        *,
        status: typing.Optional[GetAgentsSessionsRequestStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAgentsSessionsResponse:
        """
        Retrieves all research sessions for the authenticated user

        Parameters
        ----------
        status : typing.Optional[GetAgentsSessionsRequestStatus]
            Filter sessions by status

        limit : typing.Optional[int]
            Maximum number of sessions to return

        offset : typing.Optional[int]
            Number of sessions to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsResponse
            Sessions retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.list_users_research_sessions()
        """
        _response = self._raw_client.list_users_research_sessions(
            status=status, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def create_a_new_research_session(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsResponse:
        """
        Creates a new autonomous research session with specified topic and preferences

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsResponse
            Session created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.create_a_new_research_session(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_a_new_research_session(request=request, request_options=request_options)
        return _response.data

    def get_session_details(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAgentsSessionsSessionIdResponse:
        """
        Retrieves detailed information about a specific research session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdResponse
            Session details retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.get_session_details(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_session_details(session_id, request_options=request_options)
        return _response.data

    def update_session(
        self,
        session_id: str,
        *,
        preferences: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutAgentsSessionsSessionIdResponse:
        """
        Updates session preferences or status

        Parameters
        ----------
        session_id : str
            Session ID

        preferences : typing.Optional[typing.Any]

        status : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutAgentsSessionsSessionIdResponse
            Session updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.update_session(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.update_session(
            session_id, preferences=preferences, status=status, request_options=request_options
        )
        return _response.data

    def delete_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAgentsSessionsSessionIdResponse:
        """
        Stops all agents and deletes the research session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAgentsSessionsSessionIdResponse
            Session deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.delete_session(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.delete_session(session_id, request_options=request_options)
        return _response.data

    def start_agents_for_session(
        self, session_id: str, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsSessionIdAgentsStartResponse:
        """
        Starts one or more agents to begin autonomous research

        Parameters
        ----------
        session_id : str
            Session ID

        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdAgentsStartResponse
            Agents started successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.start_agents_for_session(
            session_id="sessionId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.start_agents_for_session(
            session_id, request=request, request_options=request_options
        )
        return _response.data

    def pause_session_agents(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsSessionIdAgentsPauseResponse:
        """
        Pauses all running agents in the session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdAgentsPauseResponse
            Session paused successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.pause_session_agents(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.pause_session_agents(session_id, request_options=request_options)
        return _response.data

    def stop_session_agents(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsSessionIdAgentsStopResponse:
        """
        Stops all running agents in the session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdAgentsStopResponse
            Session stopped successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.stop_session_agents(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.stop_session_agents(session_id, request_options=request_options)
        return _response.data

    def get_session_status(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAgentsSessionsSessionIdStatusResponse:
        """
        Retrieves current status and agent information for a session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdStatusResponse
            Session status retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.get_session_status(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_session_status(session_id, request_options=request_options)
        return _response.data

    def get_session_progress(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAgentsSessionsSessionIdProgressResponse:
        """
        Retrieves detailed progress information including agent status and generated artifacts

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdProgressResponse
            Progress information retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.get_session_progress(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.get_session_progress(session_id, request_options=request_options)
        return _response.data

    def list_session_artifacts(
        self,
        session_id: str,
        *,
        type: typing.Optional[GetAgentsSessionsSessionIdArtifactsRequestType] = None,
        agent_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAgentsSessionsSessionIdArtifactsResponse:
        """
        Retrieves all artifacts generated by agents in this session

        Parameters
        ----------
        session_id : str
            Session ID

        type : typing.Optional[GetAgentsSessionsSessionIdArtifactsRequestType]
            Filter artifacts by type

        agent_id : typing.Optional[str]
            Filter artifacts by agent ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdArtifactsResponse
            Artifacts retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.list_session_artifacts(
            session_id="sessionId",
        )
        """
        _response = self._raw_client.list_session_artifacts(
            session_id, type=type, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    def provide_feedback_on_session(
        self,
        session_id: str,
        *,
        type: typing.Any,
        feedback: typing.Any,
        agent_id: typing.Optional[str] = OMIT,
        artifact_id: typing.Optional[str] = OMIT,
        priority: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostAgentsSessionsSessionIdFeedbackResponse:
        """
        Submit feedback on the session, specific agents, or artifacts

        Parameters
        ----------
        session_id : str
            Session ID

        type : typing.Any

        feedback : typing.Any

        agent_id : typing.Optional[str]
            Specific agent to provide feedback on (optional)

        artifact_id : typing.Optional[str]
            Specific artifact to provide feedback on (optional)

        priority : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdFeedbackResponse
            Feedback submitted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.provide_feedback_on_session(
            session_id="sessionId",
            type={"key": "value"},
            feedback={"key": "value"},
        )
        """
        _response = self._raw_client.provide_feedback_on_session(
            session_id,
            type=type,
            feedback=feedback,
            agent_id=agent_id,
            artifact_id=artifact_id,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    def real_time_session_events(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[str]:
        """
        Server-sent events stream for real-time updates on session progress

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Event stream established

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.agents.real_time_session_events(
            session_id="sessionId",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.real_time_session_events(session_id, request_options=request_options) as r:
            yield from r.data

    def get_specific_artifact(
        self,
        artifact_id: str,
        *,
        include_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAgentsArtifactsArtifactIdResponse:
        """
        Retrieves detailed information about a specific artifact

        Parameters
        ----------
        artifact_id : str
            Artifact ID

        include_content : typing.Optional[bool]
            Whether to include the full artifact content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsArtifactsArtifactIdResponse
            Artifact retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.get_specific_artifact(
            artifact_id="artifactId",
        )
        """
        _response = self._raw_client.get_specific_artifact(
            artifact_id, include_content=include_content, request_options=request_options
        )
        return _response.data

    def download_artifact(
        self,
        artifact_id: str,
        *,
        format: typing.Optional[GetAgentsArtifactsArtifactIdDownloadRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Downloads the artifact in the requested format

        Parameters
        ----------
        artifact_id : str
            Artifact ID

        format : typing.Optional[GetAgentsArtifactsArtifactIdDownloadRequestFormat]
            Download format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Artifact download

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.download_artifact(
            artifact_id="artifactId",
        )
        """
        _response = self._raw_client.download_artifact(artifact_id, format=format, request_options=request_options)
        return _response.data


class AsyncAgentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAgentsClient
        """
        return self._raw_client

    async def list_users_research_sessions(
        self,
        *,
        status: typing.Optional[GetAgentsSessionsRequestStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAgentsSessionsResponse:
        """
        Retrieves all research sessions for the authenticated user

        Parameters
        ----------
        status : typing.Optional[GetAgentsSessionsRequestStatus]
            Filter sessions by status

        limit : typing.Optional[int]
            Maximum number of sessions to return

        offset : typing.Optional[int]
            Number of sessions to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsResponse
            Sessions retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.list_users_research_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_users_research_sessions(
            status=status, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def create_a_new_research_session(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsResponse:
        """
        Creates a new autonomous research session with specified topic and preferences

        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsResponse
            Session created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.create_a_new_research_session(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_research_session(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_session_details(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAgentsSessionsSessionIdResponse:
        """
        Retrieves detailed information about a specific research session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdResponse
            Session details retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.get_session_details(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_details(session_id, request_options=request_options)
        return _response.data

    async def update_session(
        self,
        session_id: str,
        *,
        preferences: typing.Optional[typing.Any] = OMIT,
        status: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutAgentsSessionsSessionIdResponse:
        """
        Updates session preferences or status

        Parameters
        ----------
        session_id : str
            Session ID

        preferences : typing.Optional[typing.Any]

        status : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutAgentsSessionsSessionIdResponse
            Session updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.update_session(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_session(
            session_id, preferences=preferences, status=status, request_options=request_options
        )
        return _response.data

    async def delete_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAgentsSessionsSessionIdResponse:
        """
        Stops all agents and deletes the research session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAgentsSessionsSessionIdResponse
            Session deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.delete_session(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session(session_id, request_options=request_options)
        return _response.data

    async def start_agents_for_session(
        self, session_id: str, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsSessionIdAgentsStartResponse:
        """
        Starts one or more agents to begin autonomous research

        Parameters
        ----------
        session_id : str
            Session ID

        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdAgentsStartResponse
            Agents started successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.start_agents_for_session(
                session_id="sessionId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_agents_for_session(
            session_id, request=request, request_options=request_options
        )
        return _response.data

    async def pause_session_agents(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsSessionIdAgentsPauseResponse:
        """
        Pauses all running agents in the session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdAgentsPauseResponse
            Session paused successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.pause_session_agents(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_session_agents(session_id, request_options=request_options)
        return _response.data

    async def stop_session_agents(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostAgentsSessionsSessionIdAgentsStopResponse:
        """
        Stops all running agents in the session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdAgentsStopResponse
            Session stopped successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.stop_session_agents(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_session_agents(session_id, request_options=request_options)
        return _response.data

    async def get_session_status(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAgentsSessionsSessionIdStatusResponse:
        """
        Retrieves current status and agent information for a session

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdStatusResponse
            Session status retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.get_session_status(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_status(session_id, request_options=request_options)
        return _response.data

    async def get_session_progress(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAgentsSessionsSessionIdProgressResponse:
        """
        Retrieves detailed progress information including agent status and generated artifacts

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdProgressResponse
            Progress information retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.get_session_progress(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_progress(session_id, request_options=request_options)
        return _response.data

    async def list_session_artifacts(
        self,
        session_id: str,
        *,
        type: typing.Optional[GetAgentsSessionsSessionIdArtifactsRequestType] = None,
        agent_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAgentsSessionsSessionIdArtifactsResponse:
        """
        Retrieves all artifacts generated by agents in this session

        Parameters
        ----------
        session_id : str
            Session ID

        type : typing.Optional[GetAgentsSessionsSessionIdArtifactsRequestType]
            Filter artifacts by type

        agent_id : typing.Optional[str]
            Filter artifacts by agent ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsSessionsSessionIdArtifactsResponse
            Artifacts retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.list_session_artifacts(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_session_artifacts(
            session_id, type=type, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    async def provide_feedback_on_session(
        self,
        session_id: str,
        *,
        type: typing.Any,
        feedback: typing.Any,
        agent_id: typing.Optional[str] = OMIT,
        artifact_id: typing.Optional[str] = OMIT,
        priority: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostAgentsSessionsSessionIdFeedbackResponse:
        """
        Submit feedback on the session, specific agents, or artifacts

        Parameters
        ----------
        session_id : str
            Session ID

        type : typing.Any

        feedback : typing.Any

        agent_id : typing.Optional[str]
            Specific agent to provide feedback on (optional)

        artifact_id : typing.Optional[str]
            Specific artifact to provide feedback on (optional)

        priority : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAgentsSessionsSessionIdFeedbackResponse
            Feedback submitted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.provide_feedback_on_session(
                session_id="sessionId",
                type={"key": "value"},
                feedback={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.provide_feedback_on_session(
            session_id,
            type=type,
            feedback=feedback,
            agent_id=agent_id,
            artifact_id=artifact_id,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    async def real_time_session_events(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[str]:
        """
        Server-sent events stream for real-time updates on session progress

        Parameters
        ----------
        session_id : str
            Session ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Event stream established

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.agents.real_time_session_events(
                session_id="sessionId",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.real_time_session_events(session_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_specific_artifact(
        self,
        artifact_id: str,
        *,
        include_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAgentsArtifactsArtifactIdResponse:
        """
        Retrieves detailed information about a specific artifact

        Parameters
        ----------
        artifact_id : str
            Artifact ID

        include_content : typing.Optional[bool]
            Whether to include the full artifact content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAgentsArtifactsArtifactIdResponse
            Artifact retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.get_specific_artifact(
                artifact_id="artifactId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_specific_artifact(
            artifact_id, include_content=include_content, request_options=request_options
        )
        return _response.data

    async def download_artifact(
        self,
        artifact_id: str,
        *,
        format: typing.Optional[GetAgentsArtifactsArtifactIdDownloadRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Downloads the artifact in the requested format

        Parameters
        ----------
        artifact_id : str
            Artifact ID

        format : typing.Optional[GetAgentsArtifactsArtifactIdDownloadRequestFormat]
            Download format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Artifact download

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.download_artifact(
                artifact_id="artifactId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_artifact(
            artifact_id, format=format, request_options=request_options
        )
        return _response.data
