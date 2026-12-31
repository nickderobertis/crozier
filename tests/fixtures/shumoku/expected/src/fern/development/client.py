

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.native_api_result import NativeApiResult
from .raw_client import AsyncRawDevelopmentClient, RawDevelopmentClient


OMIT = typing.cast(typing.Any, ...)


class DevelopmentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDevelopmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDevelopmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDevelopmentClient
        """
        return self._raw_client

    def post_datasources_by_id_native(
        self,
        id: str,
        *,
        method: str,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NativeApiResult:
        """
        Development-only escape hatch for loopback API automation.

        Parameters
        ----------
        id : str

        method : str

        params : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NativeApiResult
            Raw upstream result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.development.post_datasources_by_id_native(
            id="id",
            method="method",
        )
        """
        _response = self._raw_client.post_datasources_by_id_native(
            id, method=method, params=params, request_options=request_options
        )
        return _response.data


class AsyncDevelopmentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDevelopmentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDevelopmentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDevelopmentClient
        """
        return self._raw_client

    async def post_datasources_by_id_native(
        self,
        id: str,
        *,
        method: str,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NativeApiResult:
        """
        Development-only escape hatch for loopback API automation.

        Parameters
        ----------
        id : str

        method : str

        params : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NativeApiResult
            Raw upstream result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.development.post_datasources_by_id_native(
                id="id",
                method="method",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_datasources_by_id_native(
            id, method=method, params=params, request_options=request_options
        )
        return _response.data
