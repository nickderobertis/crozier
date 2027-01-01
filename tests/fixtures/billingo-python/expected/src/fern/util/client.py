

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id import Id
from ..types.server_time import ServerTime
from ..types.tax_number import TaxNumber
from .raw_client import AsyncRawUtilClient, RawUtilClient


class UtilClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUtilClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUtilClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUtilClient
        """
        return self._raw_client

    def check_tax_number(
        self, tax_number: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaxNumber:
        """
        Check the given tax number format, and NAV validate.

        Parameters
        ----------
        tax_number : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaxNumber
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.util.check_tax_number(
            tax_number="tax_number",
        )
        """
        _response = self._raw_client.check_tax_number(tax_number, request_options=request_options)
        return _response.data

    def get_id(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Id:
        """
        Retrieves the API v3 ID.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Id
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.util.get_id(
            id=1,
        )
        """
        _response = self._raw_client.get_id(id, request_options=request_options)
        return _response.data

    def get_server_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerTime:
        """
        Return the server time.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerTime
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.util.get_server_time()
        """
        _response = self._raw_client.get_server_time(request_options=request_options)
        return _response.data


class AsyncUtilClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUtilClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUtilClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUtilClient
        """
        return self._raw_client

    async def check_tax_number(
        self, tax_number: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaxNumber:
        """
        Check the given tax number format, and NAV validate.

        Parameters
        ----------
        tax_number : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaxNumber
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.util.check_tax_number(
                tax_number="tax_number",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_tax_number(tax_number, request_options=request_options)
        return _response.data

    async def get_id(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Id:
        """
        Retrieves the API v3 ID.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Id
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.util.get_id(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_id(id, request_options=request_options)
        return _response.data

    async def get_server_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerTime:
        """
        Return the server time.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerTime
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.util.get_server_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_time(request_options=request_options)
        return _response.data
