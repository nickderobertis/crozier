

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.access_control_vm import AccessControlVm
from ..types.permissions import Permissions
from .raw_client import AsyncRawAccesscontrolClient, RawAccesscontrolClient


OMIT = typing.cast(typing.Any, ...)


class AccesscontrolClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAccesscontrolClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAccesscontrolClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAccesscontrolClient
        """
        return self._raw_client

    def getconfiguration(self, *, request_options: typing.Optional[RequestOptions] = None) -> AccessControlVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessControlVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.accesscontrol.getconfiguration()
        """
        _response = self._raw_client.getconfiguration(request_options=request_options)
        return _response.data

    def updateconfiguration(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[Permissions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        name : typing.Optional[str]

        permissions : typing.Optional[Permissions]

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.accesscontrol.updateconfiguration()
        """
        _response = self._raw_client.updateconfiguration(
            id=id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data


class AsyncAccesscontrolClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAccesscontrolClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAccesscontrolClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAccesscontrolClient
        """
        return self._raw_client

    async def getconfiguration(self, *, request_options: typing.Optional[RequestOptions] = None) -> AccessControlVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessControlVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.accesscontrol.getconfiguration()


        asyncio.run(main())
        """
        _response = await self._raw_client.getconfiguration(request_options=request_options)
        return _response.data

    async def updateconfiguration(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[Permissions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        name : typing.Optional[str]

        permissions : typing.Optional[Permissions]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.accesscontrol.updateconfiguration()


        asyncio.run(main())
        """
        _response = await self._raw_client.updateconfiguration(
            id=id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data
