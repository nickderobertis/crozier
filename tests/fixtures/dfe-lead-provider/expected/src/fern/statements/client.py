

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from ..types.statement_response import StatementResponse
from ..types.statements_filter import StatementsFilter
from ..types.statements_response import StatementsResponse
from .raw_client import AsyncRawStatementsClient, RawStatementsClient


class StatementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatementsClient
        """
        return self._raw_client

    def get_statements(
        self,
        *,
        filter: typing.Optional[StatementsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatementsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[StatementsFilter]

        page : typing.Optional[PaginationFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatementsResponse
            A list of financial statements details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.statements.get_statements()
        """
        _response = self._raw_client.get_statements(filter=filter, page=page, request_options=request_options)
        return _response.data

    def get_statement(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatementResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatementResponse
            A single financial statement details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.statements.get_statement(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_statement(id, request_options=request_options)
        return _response.data


class AsyncStatementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatementsClient
        """
        return self._raw_client

    async def get_statements(
        self,
        *,
        filter: typing.Optional[StatementsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatementsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[StatementsFilter]

        page : typing.Optional[PaginationFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatementsResponse
            A list of financial statements details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.statements.get_statements()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_statements(filter=filter, page=page, request_options=request_options)
        return _response.data

    async def get_statement(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatementResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatementResponse
            A single financial statement details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.statements.get_statement(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_statement(id, request_options=request_options)
        return _response.data
