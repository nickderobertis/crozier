

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_boolean import ApiResponseBoolean
from ..types.api_response_integer import ApiResponseInteger
from ..types.api_response_list_repeatable import ApiResponseListRepeatable
from .raw_client import AsyncRawRepeaterApiClient, RawRepeaterApiClient


OMIT = typing.cast(typing.Any, ...)


class RepeaterApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRepeaterApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRepeaterApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRepeaterApiClient
        """
        return self._raw_client

    def get_period(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.repeater_api.get_period()
        """
        _response = self._raw_client.get_period(request_options=request_options)
        return _response.data

    def set_period(self, *, request: int, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.repeater_api.set_period(
            request=1,
        )
        """
        _response = self._raw_client.set_period(request=request, request_options=request_options)
        return _response.data

    def remove(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.repeater_api.remove(
            uid="uid",
        )
        """
        _response = self._raw_client.remove(uid, request_options=request_options)
        return _response.data

    def get_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListRepeatable:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListRepeatable
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.repeater_api.get_list()
        """
        _response = self._raw_client.get_list(request_options=request_options)
        return _response.data


class AsyncRepeaterApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRepeaterApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRepeaterApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRepeaterApiClient
        """
        return self._raw_client

    async def get_period(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.repeater_api.get_period()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_period(request_options=request_options)
        return _response.data

    async def set_period(self, *, request: int, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.repeater_api.set_period(
                request=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_period(request=request, request_options=request_options)
        return _response.data

    async def remove(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.repeater_api.remove(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove(uid, request_options=request_options)
        return _response.data

    async def get_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListRepeatable:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListRepeatable
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.repeater_api.get_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_list(request_options=request_options)
        return _response.data
