

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.connection import Connection
from ..types.connections_page import ConnectionsPage
from .raw_client import AsyncRawConnectionsManagementClient, RawConnectionsManagementClient


OMIT = typing.cast(typing.Any, ...)


class ConnectionsManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConnectionsManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConnectionsManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConnectionsManagementClient
        """
        return self._raw_client

    def get_connections(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        thid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConnectionsPage:
        """
        Get the list of connection records paginated

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        thid : typing.Optional[str]
            The thid of a DIDComm communication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectionsPage
            The list of connection records.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.connections_management.get_connections()
        """
        _response = self._raw_client.get_connections(
            offset=offset, limit=limit, thid=thid, request_options=request_options
        )
        return _response.data

    def create_connection(
        self, *, label: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """

        Generates a new Peer DID and creates an [Out of Band 2.0](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) invitation.
        It returns a new connection record in `InvitationGenerated` state.
        The request body may contain a `label` that can be used as a human readable alias for the connection, for example `{'label': "Bob"}`

        Parameters
        ----------
        label : typing.Optional[str]
            A human readable alias for the connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            The connection record was created successfully, and is returned in the response body.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.connections_management.create_connection(
            label="Peter",
        )
        """
        _response = self._raw_client.create_connection(label=label, request_options=request_options)
        return _response.data

    def get_connection(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        Gets an existing connection record by its unique identifier

        Parameters
        ----------
        connection_id : str
            The unique identifier of the connection record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            The connection record.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.connections_management.get_connection(
            connection_id="connectionId",
        )
        """
        _response = self._raw_client.get_connection(connection_id, request_options=request_options)
        return _response.data

    def accept_connection_invitation(
        self, *, invitation: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """

        Accepts an [Out of Band 2.0](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) invitation, generates a new Peer DID,
        and submits a Connection Request to the inviter.
        It returns a connection object in `ConnectionRequestPending` state, until the Connection Request is eventually sent to the inviter by the prism-agent's background process. The connection object state will then automatically move to `ConnectionRequestSent`.

        Parameters
        ----------
        invitation : str
            The base64-encoded raw invitation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            The invitation was successfully accepted.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.connections_management.accept_connection_invitation(
            invitation="eyJAaWQiOiIzZmE4NWY2NC01NzE3LTQ1NjItYjNmYy0yYzk2M2Y2NmFmYTYiLCJAdHlwZSI6Imh0dHBzOi8vZGlkY29tbS5vcmcvbXktZmFtaWx5LzEuMC9teS1tZXNzYWdlLXR5cGUiLCJkaWQiOiJXZ1d4cXp0ck5vb0c5MlJYdnhTVFd2IiwiaW1hZ2VVcmwiOiJodHRwOi8vMTkyLjE2OC41Ni4xMDEvaW1nL2xvZ28uanBnIiwibGFiZWwiOiJCb2IiLCJyZWNpcGllbnRLZXlzIjpbIkgzQzJBVnZMTXY2Z21NTmFtM3VWQWpacGZrY0pDd0R3blpuNnozd1htcVBWIl0sInJvdXRpbmdLZXlzIjpbIkgzQzJBVnZMTXY2Z21NTmFtM3VWQWpacGZrY0pDd0R3blpuNnozd1htcVBWIl0sInNlcnZpY2VFbmRwb2ludCI6Imh0dHA6Ly8xOTIuMTY4LjU2LjEwMTo4MDIwIn0=",
        )
        """
        _response = self._raw_client.accept_connection_invitation(
            invitation=invitation, request_options=request_options
        )
        return _response.data


class AsyncConnectionsManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConnectionsManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConnectionsManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConnectionsManagementClient
        """
        return self._raw_client

    async def get_connections(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        thid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConnectionsPage:
        """
        Get the list of connection records paginated

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        thid : typing.Optional[str]
            The thid of a DIDComm communication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectionsPage
            The list of connection records.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.connections_management.get_connections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connections(
            offset=offset, limit=limit, thid=thid, request_options=request_options
        )
        return _response.data

    async def create_connection(
        self, *, label: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """

        Generates a new Peer DID and creates an [Out of Band 2.0](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) invitation.
        It returns a new connection record in `InvitationGenerated` state.
        The request body may contain a `label` that can be used as a human readable alias for the connection, for example `{'label': "Bob"}`

        Parameters
        ----------
        label : typing.Optional[str]
            A human readable alias for the connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            The connection record was created successfully, and is returned in the response body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.connections_management.create_connection(
                label="Peter",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_connection(label=label, request_options=request_options)
        return _response.data

    async def get_connection(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        Gets an existing connection record by its unique identifier

        Parameters
        ----------
        connection_id : str
            The unique identifier of the connection record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            The connection record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.connections_management.get_connection(
                connection_id="connectionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connection(connection_id, request_options=request_options)
        return _response.data

    async def accept_connection_invitation(
        self, *, invitation: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """

        Accepts an [Out of Band 2.0](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) invitation, generates a new Peer DID,
        and submits a Connection Request to the inviter.
        It returns a connection object in `ConnectionRequestPending` state, until the Connection Request is eventually sent to the inviter by the prism-agent's background process. The connection object state will then automatically move to `ConnectionRequestSent`.

        Parameters
        ----------
        invitation : str
            The base64-encoded raw invitation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            The invitation was successfully accepted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.connections_management.accept_connection_invitation(
                invitation="eyJAaWQiOiIzZmE4NWY2NC01NzE3LTQ1NjItYjNmYy0yYzk2M2Y2NmFmYTYiLCJAdHlwZSI6Imh0dHBzOi8vZGlkY29tbS5vcmcvbXktZmFtaWx5LzEuMC9teS1tZXNzYWdlLXR5cGUiLCJkaWQiOiJXZ1d4cXp0ck5vb0c5MlJYdnhTVFd2IiwiaW1hZ2VVcmwiOiJodHRwOi8vMTkyLjE2OC41Ni4xMDEvaW1nL2xvZ28uanBnIiwibGFiZWwiOiJCb2IiLCJyZWNpcGllbnRLZXlzIjpbIkgzQzJBVnZMTXY2Z21NTmFtM3VWQWpacGZrY0pDd0R3blpuNnozd1htcVBWIl0sInJvdXRpbmdLZXlzIjpbIkgzQzJBVnZMTXY2Z21NTmFtM3VWQWpacGZrY0pDd0R3blpuNnozd1htcVBWIl0sInNlcnZpY2VFbmRwb2ludCI6Imh0dHA6Ly8xOTIuMTY4LjU2LjEwMTo4MDIwIn0=",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_connection_invitation(
            invitation=invitation, request_options=request_options
        )
        return _response.data
