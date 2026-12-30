

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.receipt import Receipt
from .raw_client import AsyncRawLimitsClient, RawLimitsClient


OMIT = typing.cast(typing.Any, ...)


class LimitsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLimitsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLimitsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLimitsClient
        """
        return self._raw_client

    def set_least(self, *, request: int, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.limits.set_least(
            request=1,
        )
        """
        _response = self._raw_client.set_least(request=request, request_options=request_options)
        return _response.data

    def set_most(self, *, request: int, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.limits.set_most(
            request=1,
        )
        """
        _response = self._raw_client.set_most(request=request, request_options=request_options)
        return _response.data

    def set_ratio(self, *, request: float, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.limits.set_ratio(
            request=1.1,
        )
        """
        _response = self._raw_client.set_ratio(request=request, request_options=request_options)
        return _response.data

    def set_step(self, *, request: float, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.limits.set_step(
            request=1.1,
        )
        """
        _response = self._raw_client.set_step(request=request, request_options=request_options)
        return _response.data

    def set_name(self, *, request: str, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.limits.set_name(
            request="string",
        )
        """
        _response = self._raw_client.set_name(request=request, request_options=request_options)
        return _response.data

    def set_code(self, *, request: str, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.limits.set_code(
            request="string",
        )
        """
        _response = self._raw_client.set_code(request=request, request_options=request_options)
        return _response.data


class AsyncLimitsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLimitsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLimitsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLimitsClient
        """
        return self._raw_client

    async def set_least(self, *, request: int, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.limits.set_least(
                request=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_least(request=request, request_options=request_options)
        return _response.data

    async def set_most(self, *, request: int, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.limits.set_most(
                request=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_most(request=request, request_options=request_options)
        return _response.data

    async def set_ratio(self, *, request: float, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.limits.set_ratio(
                request=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_ratio(request=request, request_options=request_options)
        return _response.data

    async def set_step(self, *, request: float, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.limits.set_step(
                request=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_step(request=request, request_options=request_options)
        return _response.data

    async def set_name(self, *, request: str, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.limits.set_name(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_name(request=request, request_options=request_options)
        return _response.data

    async def set_code(self, *, request: str, request_options: typing.Optional[RequestOptions] = None) -> Receipt:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.limits.set_code(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_code(request=request, request_options=request_options)
        return _response.data
