

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_response import BaseResponse
from .raw_client import AsyncRawImageMethodsClient, RawImageMethodsClient


class ImageMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImageMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImageMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImageMethodsClient
        """
        return self._raw_client

    def pull_images(
        self, *, container_ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        Post a request to pull one or more images asynchronously

        - by `container_ids` - pull images with the specific container IDs
        - by `names` - pull images with the specific image names (not implemented yet)

        Parameters
        ----------
        container_ids : typing.Optional[str]
            a list of comma separated container IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.image_methods.pull_images(
            container_ids="e4380876-d759-4b26-af1f-968a4606d399",
        )
        """
        _response = self._raw_client.pull_images(container_ids=container_ids, request_options=request_options)
        return _response.data


class AsyncImageMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImageMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImageMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImageMethodsClient
        """
        return self._raw_client

    async def pull_images(
        self, *, container_ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        Post a request to pull one or more images asynchronously

        - by `container_ids` - pull images with the specific container IDs
        - by `names` - pull images with the specific image names (not implemented yet)

        Parameters
        ----------
        container_ids : typing.Optional[str]
            a list of comma separated container IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.image_methods.pull_images(
                container_ids="e4380876-d759-4b26-af1f-968a4606d399",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pull_images(container_ids=container_ids, request_options=request_options)
        return _response.data
