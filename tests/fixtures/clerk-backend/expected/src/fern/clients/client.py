

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.client import Client
from ..types.clients_list_sorted_by_creation_date_response import ClientsListSortedByCreationDateResponse
from .raw_client import AsyncRawClientsClient, RawClientsClient


OMIT = typing.cast(typing.Any, ...)


class ClientsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClientsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClientsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClientsClient
        """
        return self._raw_client

    def listsortedbycreationdate(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientsListSortedByCreationDateResponse:
        """
        Returns a list of all clients. The clients are returned sorted by creation date,
        with the newest clients appearing first.
        Warning: the endpoint is being deprecated and will be removed in future versions.

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsListSortedByCreationDateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clients.listsortedbycreationdate()
        """
        _response = self._raw_client.listsortedbycreationdate(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def verifyclienttoken(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Client:
        """
        Verifies the client in the provided token

        Parameters
        ----------
        token : typing.Optional[str]
            A JWT Token that represents the active client.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Client
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clients.verifyclienttoken()
        """
        _response = self._raw_client.verifyclienttoken(token=token, request_options=request_options)
        return _response.data

    def getdetails(self, client_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Client:
        """
        Returns the details of a client.

        Parameters
        ----------
        client_id : str
            Client ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Client
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.clients.getdetails(
            client_id="client_id",
        )
        """
        _response = self._raw_client.getdetails(client_id, request_options=request_options)
        return _response.data


class AsyncClientsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClientsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClientsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClientsClient
        """
        return self._raw_client

    async def listsortedbycreationdate(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientsListSortedByCreationDateResponse:
        """
        Returns a list of all clients. The clients are returned sorted by creation date,
        with the newest clients appearing first.
        Warning: the endpoint is being deprecated and will be removed in future versions.

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsListSortedByCreationDateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clients.listsortedbycreationdate()


        asyncio.run(main())
        """
        _response = await self._raw_client.listsortedbycreationdate(
            limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def verifyclienttoken(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Client:
        """
        Verifies the client in the provided token

        Parameters
        ----------
        token : typing.Optional[str]
            A JWT Token that represents the active client.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Client
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clients.verifyclienttoken()


        asyncio.run(main())
        """
        _response = await self._raw_client.verifyclienttoken(token=token, request_options=request_options)
        return _response.data

    async def getdetails(self, client_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Client:
        """
        Returns the details of a client.

        Parameters
        ----------
        client_id : str
            Client ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Client
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.clients.getdetails(
                client_id="client_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getdetails(client_id, request_options=request_options)
        return _response.data
