

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_session_request import CreateSessionRequest
from ..types.generate_title_request import GenerateTitleRequest
from ..types.generate_title_response import GenerateTitleResponse
from ..types.git_diff_stats import GitDiffStats
from ..types.session import Session
from ..types.upload_session_file_response import UploadSessionFileResponse
from .raw_client import AsyncRawSessionsClient, RawSessionsClient


OMIT = typing.cast(typing.Any, ...)


class SessionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSessionsClient
        """
        return self._raw_client

    def list_sessions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        archived: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Session]:
        """
        List sessions with optional pagination and search.

        Args:
            limit: Maximum number of sessions to return (default 100, max 500).
            offset: Number of sessions to skip (default 0).
            q: Optional search query to filter by title or work_dir.
            archived: Filter by archived status.
                - None (default): Only return non-archived sessions.
                - True: Only return archived sessions.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        q : typing.Optional[str]

        archived : typing.Optional[bool]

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
        client.sessions.list_sessions()
        """
        _response = self._raw_client.list_sessions(
            limit=limit, offset=offset, q=q, archived=archived, request_options=request_options
        )
        return _response.data

    def create_session(
        self,
        *,
        request: typing.Optional[CreateSessionRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Create a new session.

        Parameters
        ----------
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
        client.sessions.create_session(
            request=CreateSessionRequest(),
        )
        """
        _response = self._raw_client.create_session(request=request, request_options=request_options)
        return _response.data

    def get_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[Session]:
        """
        Get a session by ID.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Session]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sessions.get_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.get_session(session_id, request_options=request_options)
        return _response.data

    def delete_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete a session.

        Parameters
        ----------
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
        client.sessions.delete_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.delete_session(session_id, request_options=request_options)
        return _response.data

    def update_session(
        self,
        session_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Update a session (e.g., rename title or archive/unarchive).

        Parameters
        ----------
        session_id : str

        title : typing.Optional[str]

        archived : typing.Optional[bool]
            Archive or unarchive the session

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
        client.sessions.update_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.update_session(
            session_id, title=title, archived=archived, request_options=request_options
        )
        return _response.data

    def upload_session_file(
        self, session_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadSessionFileResponse:
        """
        Upload a file to a session.

        Parameters
        ----------
        session_id : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadSessionFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sessions.upload_session_file(
            session_id="session_id",
        )
        """
        _response = self._raw_client.upload_session_file(session_id, file=file, request_options=request_options)
        return _response.data

    def get_session_upload_file(
        self, session_id: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get a file from a session's uploads directory.

        Parameters
        ----------
        session_id : str

        path : str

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
        client.sessions.get_session_upload_file(
            session_id="session_id",
            path="path",
        )
        """
        _response = self._raw_client.get_session_upload_file(session_id, path, request_options=request_options)
        return _response.data

    def get_session_file(
        self, session_id: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get a file or list directory from session work directory.

        Parameters
        ----------
        session_id : str

        path : str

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
        client.sessions.get_session_file(
            session_id="session_id",
            path="path",
        )
        """
        _response = self._raw_client.get_session_file(session_id, path, request_options=request_options)
        return _response.data

    def generate_session_title(
        self,
        session_id: str,
        *,
        request: typing.Optional[GenerateTitleRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GenerateTitleResponse:
        """
        Generate a concise session title using AI based on the first conversation turn.

        If request body is empty or parameters are missing, the backend will
        automatically read the first turn from wire.jsonl.

        Parameters
        ----------
        session_id : str

        request : typing.Optional[GenerateTitleRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenerateTitleResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, GenerateTitleRequest

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sessions.generate_session_title(
            session_id="session_id",
            request=GenerateTitleRequest(),
        )
        """
        _response = self._raw_client.generate_session_title(
            session_id, request=request, request_options=request_options
        )
        return _response.data

    def get_session_git_diff(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GitDiffStats:
        """
        get git diff stats for the session's work directory

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GitDiffStats
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sessions.get_session_git_diff(
            session_id="session_id",
        )
        """
        _response = self._raw_client.get_session_git_diff(session_id, request_options=request_options)
        return _response.data


class AsyncSessionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSessionsClient
        """
        return self._raw_client

    async def list_sessions(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        archived: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Session]:
        """
        List sessions with optional pagination and search.

        Args:
            limit: Maximum number of sessions to return (default 100, max 500).
            offset: Number of sessions to skip (default 0).
            q: Optional search query to filter by title or work_dir.
            archived: Filter by archived status.
                - None (default): Only return non-archived sessions.
                - True: Only return archived sessions.

        Parameters
        ----------
        limit : typing.Optional[int]

        offset : typing.Optional[int]

        q : typing.Optional[str]

        archived : typing.Optional[bool]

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
            await client.sessions.list_sessions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sessions(
            limit=limit, offset=offset, q=q, archived=archived, request_options=request_options
        )
        return _response.data

    async def create_session(
        self,
        *,
        request: typing.Optional[CreateSessionRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Create a new session.

        Parameters
        ----------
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
            await client.sessions.create_session(
                request=CreateSessionRequest(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_session(request=request, request_options=request_options)
        return _response.data

    async def get_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[Session]:
        """
        Get a session by ID.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Session]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sessions.get_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session(session_id, request_options=request_options)
        return _response.data

    async def delete_session(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete a session.

        Parameters
        ----------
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
            await client.sessions.delete_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_session(session_id, request_options=request_options)
        return _response.data

    async def update_session(
        self,
        session_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Session:
        """
        Update a session (e.g., rename title or archive/unarchive).

        Parameters
        ----------
        session_id : str

        title : typing.Optional[str]

        archived : typing.Optional[bool]
            Archive or unarchive the session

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
            await client.sessions.update_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_session(
            session_id, title=title, archived=archived, request_options=request_options
        )
        return _response.data

    async def upload_session_file(
        self, session_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadSessionFileResponse:
        """
        Upload a file to a session.

        Parameters
        ----------
        session_id : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadSessionFileResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sessions.upload_session_file(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_session_file(session_id, file=file, request_options=request_options)
        return _response.data

    async def get_session_upload_file(
        self, session_id: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get a file from a session's uploads directory.

        Parameters
        ----------
        session_id : str

        path : str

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
            await client.sessions.get_session_upload_file(
                session_id="session_id",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_upload_file(session_id, path, request_options=request_options)
        return _response.data

    async def get_session_file(
        self, session_id: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get a file or list directory from session work directory.

        Parameters
        ----------
        session_id : str

        path : str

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
            await client.sessions.get_session_file(
                session_id="session_id",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_file(session_id, path, request_options=request_options)
        return _response.data

    async def generate_session_title(
        self,
        session_id: str,
        *,
        request: typing.Optional[GenerateTitleRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GenerateTitleResponse:
        """
        Generate a concise session title using AI based on the first conversation turn.

        If request body is empty or parameters are missing, the backend will
        automatically read the first turn from wire.jsonl.

        Parameters
        ----------
        session_id : str

        request : typing.Optional[GenerateTitleRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenerateTitleResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GenerateTitleRequest

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sessions.generate_session_title(
                session_id="session_id",
                request=GenerateTitleRequest(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_session_title(
            session_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_session_git_diff(
        self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GitDiffStats:
        """
        get git diff stats for the session's work directory

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GitDiffStats
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sessions.get_session_git_diff(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session_git_diff(session_id, request_options=request_options)
        return _response.data
