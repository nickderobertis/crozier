

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.image_state import ImageState
from ..types.image_state_stream import ImageStateStream
from .raw_client import AsyncRawImageClient, RawImageClient


OMIT = typing.cast(typing.Any, ...)


class ImageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImageClient
        """
        return self._raw_client

    def get_image_state(self, *, request_options: typing.Optional[RequestOptions] = None) -> ImageState:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImageState
            Image state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image.get_image_state()
        """
        _response = self._raw_client.get_image_state(request_options=request_options)
        return _response.data

    def post_image_state(
        self,
        *,
        stream: typing.Optional[ImageStateStream] = OMIT,
        flip_horizontal: typing.Optional[bool] = OMIT,
        flip_vertical: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        stream : typing.Optional[ImageStateStream]

        flip_horizontal : typing.Optional[bool]

        flip_vertical : typing.Optional[bool]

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
        )
        client.image.post_image_state()
        """
        _response = self._raw_client.post_image_state(
            stream=stream, flip_horizontal=flip_horizontal, flip_vertical=flip_vertical, request_options=request_options
        )
        return _response.data


class AsyncImageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImageClient
        """
        return self._raw_client

    async def get_image_state(self, *, request_options: typing.Optional[RequestOptions] = None) -> ImageState:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImageState
            Image state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image.get_image_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_image_state(request_options=request_options)
        return _response.data

    async def post_image_state(
        self,
        *,
        stream: typing.Optional[ImageStateStream] = OMIT,
        flip_horizontal: typing.Optional[bool] = OMIT,
        flip_vertical: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        stream : typing.Optional[ImageStateStream]

        flip_horizontal : typing.Optional[bool]

        flip_vertical : typing.Optional[bool]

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
        )


        async def main() -> None:
            await client.image.post_image_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_image_state(
            stream=stream, flip_horizontal=flip_horizontal, flip_vertical=flip_vertical, request_options=request_options
        )
        return _response.data
