

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.instance_status import InstanceStatus
from .raw_client import AsyncRawInstanceServiceV1Client, RawInstanceServiceV1Client


class InstanceServiceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInstanceServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInstanceServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInstanceServiceV1Client
        """
        return self._raw_client

    def get_instance_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[InstanceStatus]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[InstanceStatus]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.instance_service_v1.get_instance_status()
        """
        _response = self._raw_client.get_instance_status(request_options=request_options)
        return _response.data

    def clear_instance_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.instance_service_v1.clear_instance_status()
        """
        _response = self._raw_client.clear_instance_status(request_options=request_options)
        return _response.data


class AsyncInstanceServiceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInstanceServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInstanceServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInstanceServiceV1Client
        """
        return self._raw_client

    async def get_instance_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[InstanceStatus]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[InstanceStatus]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.instance_service_v1.get_instance_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_instance_status(request_options=request_options)
        return _response.data

    async def clear_instance_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.instance_service_v1.clear_instance_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_instance_status(request_options=request_options)
        return _response.data
