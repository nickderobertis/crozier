

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawErrorCodesClient, RawErrorCodesClient


class ErrorCodesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawErrorCodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawErrorCodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawErrorCodesClient
        """
        return self._raw_client

    def get500(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.error_codes.get500()
        """
        _response = self._raw_client.get500(request_options=request_options)
        return _response.data

    def get400(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.error_codes.get400()
        """
        _response = self._raw_client.get400(request_options=request_options)
        return _response.data

    def get501(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.error_codes.get501()
        """
        _response = self._raw_client.get501(request_options=request_options)
        return _response.data

    def catch412globalerror(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.error_codes.catch412globalerror()
        """
        _response = self._raw_client.catch412globalerror(request_options=request_options)
        return _response.data

    def get401(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.error_codes.get401()
        """
        _response = self._raw_client.get401(request_options=request_options)
        return _response.data


class AsyncErrorCodesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawErrorCodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawErrorCodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawErrorCodesClient
        """
        return self._raw_client

    async def get500(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.error_codes.get500()


        asyncio.run(main())
        """
        _response = await self._raw_client.get500(request_options=request_options)
        return _response.data

    async def get400(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.error_codes.get400()


        asyncio.run(main())
        """
        _response = await self._raw_client.get400(request_options=request_options)
        return _response.data

    async def get501(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.error_codes.get501()


        asyncio.run(main())
        """
        _response = await self._raw_client.get501(request_options=request_options)
        return _response.data

    async def catch412globalerror(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.error_codes.catch412globalerror()


        asyncio.run(main())
        """
        _response = await self._raw_client.catch412globalerror(request_options=request_options)
        return _response.data

    async def get401(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.error_codes.get401()


        asyncio.run(main())
        """
        _response = await self._raw_client.get401(request_options=request_options)
        return _response.data
