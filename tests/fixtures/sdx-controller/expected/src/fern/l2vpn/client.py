

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.connection import Connection
from ..types.l2vpn_body import L2VpnBody
from ..types.l2vpn_service_id_body import L2VpnServiceIdBody
from .raw_client import AsyncRawL2VpnClient, RawL2VpnClient


OMIT = typing.cast(typing.Any, ...)


class L2VpnClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawL2VpnClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawL2VpnClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawL2VpnClient
        """
        return self._raw_client

    def get_connections(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Connection]:
        """
        connection details

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Connection]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.l2vpn.get_connections()
        """
        _response = self._raw_client.get_connections(request_options=request_options)
        return _response.data

    def place_connection(
        self, *, request: L2VpnBody, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        Parameters
        ----------
        request : L2VpnBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        import datetime

        from fern import Connection, ConnectionStatus, FernApi, Port

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.l2vpn.place_connection(
            request=Connection(
                id="id",
                name="name",
                ingress_port=Port(
                    id="id",
                    name="urn:sdx:port:amlight.net:Novi06:9",
                    short_name="9",
                    node="urn:sdx:port:amlight.net:Novi06",
                    state="enabled",
                    status="up",
                ),
                egress_port=Port(
                    id="id",
                    name="urn:sdx:port:amlight.net:Novi06:10",
                    short_name="10",
                    node="urn:sdx:port:amlight.net:Novi06",
                    state="enabled",
                    status="up",
                ),
                quantity=0,
                start_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                end_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                status=ConnectionStatus.SUCCESS,
                complete=False,
            ),
        )
        """
        _response = self._raw_client.place_connection(request=request, request_options=request_options)
        return _response.data

    def get_archived_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        archived connection details

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.l2vpn.get_archived_connections()
        """
        _response = self._raw_client.get_archived_connections(request_options=request_options)
        return _response.data

    def get_connection_by_id(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        connection details

        Parameters
        ----------
        service_id : str
            ID of l2vpn connection that needs to be fetched

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.l2vpn.get_connection_by_id(
            service_id="service_id",
        )
        """
        _response = self._raw_client.get_connection_by_id(service_id, request_options=request_options)
        return _response.data

    def delete_connection(self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        delete a connection

        Parameters
        ----------
        service_id : str
            ID of the connection that needs to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.l2vpn.delete_connection(
            service_id="service_id",
        )
        """
        _response = self._raw_client.delete_connection(service_id, request_options=request_options)
        return _response.data

    def patch_connection(
        self, service_id: str, *, request: L2VpnServiceIdBody, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        Parameters
        ----------
        service_id : str
            ID of l2vpn connection that needs to be changed

        request : L2VpnServiceIdBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        import datetime

        from fern import Connection, ConnectionStatus, FernApi, Port

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.l2vpn.patch_connection(
            service_id="service_id",
            request=Connection(
                id="id",
                name="name",
                ingress_port=Port(
                    id="id",
                    name="urn:sdx:port:amlight.net:Novi06:9",
                    short_name="9",
                    node="urn:sdx:port:amlight.net:Novi06",
                    state="enabled",
                    status="up",
                ),
                egress_port=Port(
                    id="id",
                    name="urn:sdx:port:amlight.net:Novi06:10",
                    short_name="10",
                    node="urn:sdx:port:amlight.net:Novi06",
                    state="enabled",
                    status="up",
                ),
                quantity=0,
                start_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                end_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                status=ConnectionStatus.SUCCESS,
                complete=False,
            ),
        )
        """
        _response = self._raw_client.patch_connection(service_id, request=request, request_options=request_options)
        return _response.data

    def get_archived_connections_by_id(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        connection historical events

        Parameters
        ----------
        service_id : str
            ID of l2vpn connection for querying history

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.l2vpn.get_archived_connections_by_id(
            service_id="service_id",
        )
        """
        _response = self._raw_client.get_archived_connections_by_id(service_id, request_options=request_options)
        return _response.data


class AsyncL2VpnClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawL2VpnClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawL2VpnClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawL2VpnClient
        """
        return self._raw_client

    async def get_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Connection]:
        """
        connection details

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Connection]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.l2vpn.get_connections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connections(request_options=request_options)
        return _response.data

    async def place_connection(
        self, *, request: L2VpnBody, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        Parameters
        ----------
        request : L2VpnBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Connection, ConnectionStatus, Port

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.l2vpn.place_connection(
                request=Connection(
                    id="id",
                    name="name",
                    ingress_port=Port(
                        id="id",
                        name="urn:sdx:port:amlight.net:Novi06:9",
                        short_name="9",
                        node="urn:sdx:port:amlight.net:Novi06",
                        state="enabled",
                        status="up",
                    ),
                    egress_port=Port(
                        id="id",
                        name="urn:sdx:port:amlight.net:Novi06:10",
                        short_name="10",
                        node="urn:sdx:port:amlight.net:Novi06",
                        state="enabled",
                        status="up",
                    ),
                    quantity=0,
                    start_time=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    end_time=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    status=ConnectionStatus.SUCCESS,
                    complete=False,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.place_connection(request=request, request_options=request_options)
        return _response.data

    async def get_archived_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        archived connection details

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.l2vpn.get_archived_connections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_archived_connections(request_options=request_options)
        return _response.data

    async def get_connection_by_id(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        connection details

        Parameters
        ----------
        service_id : str
            ID of l2vpn connection that needs to be fetched

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.l2vpn.get_connection_by_id(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connection_by_id(service_id, request_options=request_options)
        return _response.data

    async def delete_connection(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        delete a connection

        Parameters
        ----------
        service_id : str
            ID of the connection that needs to be deleted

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.l2vpn.delete_connection(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_connection(service_id, request_options=request_options)
        return _response.data

    async def patch_connection(
        self, service_id: str, *, request: L2VpnServiceIdBody, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        Parameters
        ----------
        service_id : str
            ID of l2vpn connection that needs to be changed

        request : L2VpnServiceIdBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Connection, ConnectionStatus, Port

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.l2vpn.patch_connection(
                service_id="service_id",
                request=Connection(
                    id="id",
                    name="name",
                    ingress_port=Port(
                        id="id",
                        name="urn:sdx:port:amlight.net:Novi06:9",
                        short_name="9",
                        node="urn:sdx:port:amlight.net:Novi06",
                        state="enabled",
                        status="up",
                    ),
                    egress_port=Port(
                        id="id",
                        name="urn:sdx:port:amlight.net:Novi06:10",
                        short_name="10",
                        node="urn:sdx:port:amlight.net:Novi06",
                        state="enabled",
                        status="up",
                    ),
                    quantity=0,
                    start_time=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    end_time=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    status=ConnectionStatus.SUCCESS,
                    complete=False,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_connection(
            service_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_archived_connections_by_id(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Connection:
        """
        connection historical events

        Parameters
        ----------
        service_id : str
            ID of l2vpn connection for querying history

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Connection
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.l2vpn.get_archived_connections_by_id(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_archived_connections_by_id(service_id, request_options=request_options)
        return _response.data
