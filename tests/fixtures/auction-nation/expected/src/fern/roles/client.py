

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.permissions import Permissions
from ..types.roles_vm import RolesVm
from .raw_client import AsyncRawRolesClient, RawRolesClient


OMIT = typing.cast(typing.Any, ...)


class RolesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRolesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRolesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRolesClient
        """
        return self._raw_client

    def getroles(self, *, request_options: typing.Optional[RequestOptions] = None) -> RolesVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RolesVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.roles.getroles()
        """
        _response = self._raw_client.getroles(request_options=request_options)
        return _response.data

    def postrole(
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
        client.roles.postrole()
        """
        _response = self._raw_client.postrole(
            id=id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data

    def putrole(
        self,
        id_: typing.Optional[str],
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[Permissions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : typing.Optional[str]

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
        client.roles.putrole(
            id_="id",
        )
        """
        _response = self._raw_client.putrole(
            id_, id=id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data

    def deleterole(self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[str]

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
        client.roles.deleterole(
            id="id",
        )
        """
        _response = self._raw_client.deleterole(id, request_options=request_options)
        return _response.data


class AsyncRolesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRolesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRolesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRolesClient
        """
        return self._raw_client

    async def getroles(self, *, request_options: typing.Optional[RequestOptions] = None) -> RolesVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RolesVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.roles.getroles()


        asyncio.run(main())
        """
        _response = await self._raw_client.getroles(request_options=request_options)
        return _response.data

    async def postrole(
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
            await client.roles.postrole()


        asyncio.run(main())
        """
        _response = await self._raw_client.postrole(
            id=id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data

    async def putrole(
        self,
        id_: typing.Optional[str],
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[Permissions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : typing.Optional[str]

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
            await client.roles.putrole(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.putrole(
            id_, id=id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data

    async def deleterole(
        self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[str]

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
            await client.roles.deleterole(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deleterole(id, request_options=request_options)
        return _response.data
