

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_response import BaseResponse
from .raw_client import AsyncRawContainerMethodsClient, RawContainerMethodsClient


class ContainerMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContainerMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContainerMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContainerMethodsClient
        """
        return self._raw_client

    def recreate_container_by_id(
        self,
        id: str,
        *,
        pull: typing.Optional[bool] = None,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            Container ID in the Docker runtime

        pull : typing.Optional[bool]
            Try to pull the latest image from the registry

        force : typing.Optional[bool]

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
        client.container_methods.recreate_container_by_id(
            id="09e70f4a7dd3fc43de6a1bc40d45c79f857544e13679e5b1a47409034a7ce621",
        )
        """
        _response = self._raw_client.recreate_container_by_id(
            id, pull=pull, force=force, request_options=request_options
        )
        return _response.data

    def check_container_health_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        By default this method simply check if the WebUI port of the app returns `200 OK` status code.

        Custom health check procedure will be implemented in the future.

        > This method works for legacy apps running on DappsterOS v0.4.3 and earlier.
        > For compose app, use `GET /compose/{id}/healthcheck` instead.

        Parameters
        ----------
        id : str
            Container ID in the Docker runtime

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
        client.container_methods.check_container_health_by_id(
            id="09e70f4a7dd3fc43de6a1bc40d45c79f857544e13679e5b1a47409034a7ce621",
        )
        """
        _response = self._raw_client.check_container_health_by_id(id, request_options=request_options)
        return _response.data


class AsyncContainerMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContainerMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContainerMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContainerMethodsClient
        """
        return self._raw_client

    async def recreate_container_by_id(
        self,
        id: str,
        *,
        pull: typing.Optional[bool] = None,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            Container ID in the Docker runtime

        pull : typing.Optional[bool]
            Try to pull the latest image from the registry

        force : typing.Optional[bool]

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
            await client.container_methods.recreate_container_by_id(
                id="09e70f4a7dd3fc43de6a1bc40d45c79f857544e13679e5b1a47409034a7ce621",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.recreate_container_by_id(
            id, pull=pull, force=force, request_options=request_options
        )
        return _response.data

    async def check_container_health_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        By default this method simply check if the WebUI port of the app returns `200 OK` status code.

        Custom health check procedure will be implemented in the future.

        > This method works for legacy apps running on DappsterOS v0.4.3 and earlier.
        > For compose app, use `GET /compose/{id}/healthcheck` instead.

        Parameters
        ----------
        id : str
            Container ID in the Docker runtime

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
            await client.container_methods.check_container_health_by_id(
                id="09e70f4a7dd3fc43de6a1bc40d45c79f857544e13679e5b1a47409034a7ce621",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_container_health_by_id(id, request_options=request_options)
        return _response.data
