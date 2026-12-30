

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user_settings import UserSettings
from .raw_client import AsyncRawSettingsClient, RawSettingsClient


class SettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettingsClient
        """
        return self._raw_client

    def get_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, typing.Any]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get system settings

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.get_settings()
        """
        _response = self._raw_client.get_settings(request_options=request_options)
        return _response.data

    def update_authorizations(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.update_authorizations()
        """
        _response = self._raw_client.update_authorizations(request_options=request_options)
        return _response.data

    def get_service_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get service users who could be used as workflow actor

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.get_service_users()
        """
        _response = self._raw_client.get_service_users(request_options=request_options)
        return _response.data

    def get_user_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserSettings:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get user-specific settings

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSettings


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.get_user_settings()
        """
        _response = self._raw_client.get_user_settings(request_options=request_options)
        return _response.data

    def get_user_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get current user effective permissions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.get_user_permissions()
        """
        _response = self._raw_client.get_user_permissions(request_options=request_options)
        return _response.data


class AsyncSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettingsClient
        """
        return self._raw_client

    async def get_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get system settings

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.get_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_settings(request_options=request_options)
        return _response.data

    async def update_authorizations(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.update_authorizations()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_authorizations(request_options=request_options)
        return _response.data

    async def get_service_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get service users who could be used as workflow actor

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.get_service_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_users(request_options=request_options)
        return _response.data

    async def get_user_settings(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserSettings:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get user-specific settings

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserSettings


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.get_user_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_settings(request_options=request_options)
        return _response.data

    async def get_user_permissions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get current user effective permissions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.get_user_permissions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_permissions(request_options=request_options)
        return _response.data
