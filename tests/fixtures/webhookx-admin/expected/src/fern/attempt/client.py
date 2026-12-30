

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attempt import Attempt
from ..types.get_workspaces_ws_id_attempts_request_attempted_at import GetWorkspacesWsIdAttemptsRequestAttemptedAt
from ..types.get_workspaces_ws_id_attempts_request_created_at import GetWorkspacesWsIdAttemptsRequestCreatedAt
from .raw_client import AsyncRawAttemptClient, RawAttemptClient
from .types.get_workspaces_ws_id_attempts_request_sort import GetWorkspacesWsIdAttemptsRequestSort
from .types.get_workspaces_ws_id_attempts_response_one import GetWorkspacesWsIdAttemptsResponseOne


class AttemptClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAttemptClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAttemptClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAttemptClient
        """
        return self._raw_client

    def list_webhook_attempts(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdAttemptsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt] = None,
        event_id: typing.Optional[str] = None,
        endpoint_id: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        attempted_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdAttemptsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdAttemptsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_id : typing.Optional[str]
            event_id filter

        endpoint_id : typing.Optional[str]
            endpoint_id filter

        status : typing.Optional[str]
            status filter

        attempted_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt]
            attempted_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdAttemptsResponseOne
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.attempt.list_webhook_attempts(
            ws_id="default",
        )
        """
        _response = self._raw_client.list_webhook_attempts(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            created_at=created_at,
            event_id=event_id,
            endpoint_id=endpoint_id,
            status=status,
            attempted_at=attempted_at,
            request_options=request_options,
        )
        return _response.data

    def retrieve_a_webhook_attempt(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Attempt:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attempt
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.attempt.retrieve_a_webhook_attempt(
            ws_id="default",
            id="id",
        )
        """
        _response = self._raw_client.retrieve_a_webhook_attempt(ws_id, id, request_options=request_options)
        return _response.data


class AsyncAttemptClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAttemptClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAttemptClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAttemptClient
        """
        return self._raw_client

    async def list_webhook_attempts(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdAttemptsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt] = None,
        event_id: typing.Optional[str] = None,
        endpoint_id: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        attempted_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetWorkspacesWsIdAttemptsResponseOne:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdAttemptsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_id : typing.Optional[str]
            event_id filter

        endpoint_id : typing.Optional[str]
            endpoint_id filter

        status : typing.Optional[str]
            status filter

        attempted_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt]
            attempted_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWorkspacesWsIdAttemptsResponseOne
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.attempt.list_webhook_attempts(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_webhook_attempts(
            ws_id,
            page_no=page_no,
            page_size=page_size,
            limit=limit,
            sort=sort,
            after=after,
            before=before,
            created_at=created_at,
            event_id=event_id,
            endpoint_id=endpoint_id,
            status=status,
            attempted_at=attempted_at,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_a_webhook_attempt(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Attempt:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attempt
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.attempt.retrieve_a_webhook_attempt(
                ws_id="default",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_a_webhook_attempt(ws_id, id, request_options=request_options)
        return _response.data
