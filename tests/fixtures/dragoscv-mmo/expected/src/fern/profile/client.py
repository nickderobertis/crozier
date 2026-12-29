

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawProfileClient, RawProfileClient
from .types.profile_get_response import ProfileGetResponse
from .types.profile_put_response import ProfilePutResponse


OMIT = typing.cast(typing.Any, ...)


class ProfileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileClient
        """
        return self._raw_client

    def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProfileGetResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileGetResponse
            Profile

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.profile.get()
        """
        _response = self._raw_client.get(request_options=request_options)
        return _response.data

    def put(
        self, *, profile: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ProfilePutResponse:
        """
        Maximum 256 KB.

        Parameters
        ----------
        profile : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfilePutResponse
            Stored

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.profile.put(
            profile={"key": "value"},
        )
        """
        _response = self._raw_client.put(profile=profile, request_options=request_options)
        return _response.data


class AsyncProfileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileClient
        """
        return self._raw_client

    async def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProfileGetResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileGetResponse
            Profile

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(request_options=request_options)
        return _response.data

    async def put(
        self, *, profile: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ProfilePutResponse:
        """
        Maximum 256 KB.

        Parameters
        ----------
        profile : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfilePutResponse
            Stored

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile.put(
                profile={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put(profile=profile, request_options=request_options)
        return _response.data
