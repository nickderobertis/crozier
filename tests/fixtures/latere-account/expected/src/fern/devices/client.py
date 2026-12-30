

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device import Device
from .raw_client import AsyncRawDevicesClient, RawDevicesClient
from .types.list_devices_response import ListDevicesResponse


OMIT = typing.cast(typing.Any, ...)


class DevicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDevicesClient
        """
        return self._raw_client

    def list_devices(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListDevicesResponse:
        """
        The caller's computers that are not removed, oldest first, each with what it reports while it is connected: whether it is online, when it was last heard from, its operating system and architecture, the folders it lets a session use and the network it allows. A computer is the caller's in every context, so the list is the same whichever context the token names. `limit` is how many computers one person may hold. A token minted from a key, or a hosted agent's, is refused `person_required`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDevicesResponse
            The caller's computers.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.list_devices()
        """
        _response = self._raw_client.list_devices(request_options=request_options)
        return _response.data

    def remove_device(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes one of the caller's computers for good: its keys are revoked, its connection is closed and its sessions' work there ends. Connecting the computer again makes a new one. A computer that is removed is not found.

        Parameters
        ----------
        id : str
            A computer's id, `dev-` and 16 characters, as the list answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.remove_device(
            id="id",
        )
        """
        _response = self._raw_client.remove_device(id, request_options=request_options)
        return _response.data

    def rename_device(self, id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> Device:
        """
        Gives one of the caller's computers a new name, trimmed, of 1 to 64 characters. The body is `{"name": "..."}` and nothing else.

        Parameters
        ----------
        id : str
            A computer's id, `dev-` and 16 characters, as the list answers it.

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Device
            The computer with its new name.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.rename_device(
            id="id",
            name="Work laptop",
        )
        """
        _response = self._raw_client.rename_device(id, name=name, request_options=request_options)
        return _response.data


class AsyncDevicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDevicesClient
        """
        return self._raw_client

    async def list_devices(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListDevicesResponse:
        """
        The caller's computers that are not removed, oldest first, each with what it reports while it is connected: whether it is online, when it was last heard from, its operating system and architecture, the folders it lets a session use and the network it allows. A computer is the caller's in every context, so the list is the same whichever context the token names. `limit` is how many computers one person may hold. A token minted from a key, or a hosted agent's, is refused `person_required`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListDevicesResponse
            The caller's computers.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.list_devices()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_devices(request_options=request_options)
        return _response.data

    async def remove_device(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes one of the caller's computers for good: its keys are revoked, its connection is closed and its sessions' work there ends. Connecting the computer again makes a new one. A computer that is removed is not found.

        Parameters
        ----------
        id : str
            A computer's id, `dev-` and 16 characters, as the list answers it.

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.remove_device(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_device(id, request_options=request_options)
        return _response.data

    async def rename_device(
        self, id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Device:
        """
        Gives one of the caller's computers a new name, trimmed, of 1 to 64 characters. The body is `{"name": "..."}` and nothing else.

        Parameters
        ----------
        id : str
            A computer's id, `dev-` and 16 characters, as the list answers it.

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Device
            The computer with its new name.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.rename_device(
                id="id",
                name="Work laptop",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_device(id, name=name, request_options=request_options)
        return _response.data
