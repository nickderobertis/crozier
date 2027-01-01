

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.status import Status
from .raw_client import AsyncRawStatusControllerClient, RawStatusControllerClient


class StatusControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatusControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatusControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatusControllerClient
        """
        return self._raw_client

    def status_check_user_service_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> Status:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Status
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.status_controller.status_check_user_service_status()
        """
        _response = self._raw_client.status_check_user_service_status(request_options=request_options)
        return _response.data


class AsyncStatusControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatusControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatusControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatusControllerClient
        """
        return self._raw_client

    async def status_check_user_service_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Status:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Status
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.status_controller.status_check_user_service_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.status_check_user_service_status(request_options=request_options)
        return _response.data
