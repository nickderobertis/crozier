

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.license_response_dto import LicenseResponseDto
from ..types.server_about_response_dto import ServerAboutResponseDto
from ..types.server_apk_links_dto import ServerApkLinksDto
from ..types.server_config_dto import ServerConfigDto
from ..types.server_features_dto import ServerFeaturesDto
from ..types.server_media_types_response_dto import ServerMediaTypesResponseDto
from ..types.server_ping_response import ServerPingResponse
from ..types.server_stats_response_dto import ServerStatsResponseDto
from ..types.server_storage_response_dto import ServerStorageResponseDto
from ..types.server_version_history_response_dto import ServerVersionHistoryResponseDto
from ..types.server_version_response_dto import ServerVersionResponseDto
from ..types.version_check_state_response_dto import VersionCheckStateResponseDto
from .raw_client import AsyncRawServerClient, RawServerClient


OMIT = typing.cast(typing.Any, ...)


class ServerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServerClient
        """
        return self._raw_client

    def get_about_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerAboutResponseDto:
        """
        Retrieve a list of information about the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerAboutResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_about_info()
        """
        _response = self._raw_client.get_about_info(request_options=request_options)
        return _response.data

    def get_apk_links(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerApkLinksDto:
        """
        Retrieve links to the APKs for the current server version.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerApkLinksDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_apk_links()
        """
        _response = self._raw_client.get_apk_links(request_options=request_options)
        return _response.data

    def get_server_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerConfigDto:
        """
        Retrieve the current server configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_server_config()
        """
        _response = self._raw_client.get_server_config(request_options=request_options)
        return _response.data

    def get_server_features(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerFeaturesDto:
        """
        Retrieve available features supported by this server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerFeaturesDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_server_features()
        """
        _response = self._raw_client.get_server_features(request_options=request_options)
        return _response.data

    def get_server_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> LicenseResponseDto:
        """
        Retrieve information about whether the server currently has a product key registered.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicenseResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_server_license()
        """
        _response = self._raw_client.get_server_license(request_options=request_options)
        return _response.data

    def set_server_license(
        self, *, activation_key: str, license_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LicenseResponseDto:
        """
        Validate and set the server product key if successful.

        Parameters
        ----------
        activation_key : str
            Activation key

        license_key : str
            License key (format: /^IM(SV|CL)(-[\\dA-Za-z]{4}){8}$/)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicenseResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.set_server_license(
            activation_key="activationKey",
            license_key="licenseKey",
        )
        """
        _response = self._raw_client.set_server_license(
            activation_key=activation_key, license_key=license_key, request_options=request_options
        )
        return _response.data

    def delete_server_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the currently set server product key.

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.delete_server_license()
        """
        _response = self._raw_client.delete_server_license(request_options=request_options)
        return _response.data

    def get_supported_media_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerMediaTypesResponseDto:
        """
        Retrieve all media types supported by the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerMediaTypesResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_supported_media_types()
        """
        _response = self._raw_client.get_supported_media_types(request_options=request_options)
        return _response.data

    def ping_server(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerPingResponse:
        """
        Pong

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerPingResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.ping_server()
        """
        _response = self._raw_client.ping_server(request_options=request_options)
        return _response.data

    def get_server_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerStatsResponseDto:
        """
        Retrieve statistics about the entire Immich instance such as asset counts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerStatsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_server_statistics()
        """
        _response = self._raw_client.get_server_statistics(request_options=request_options)
        return _response.data

    def get_storage(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerStorageResponseDto:
        """
        Retrieve the current storage utilization information of the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerStorageResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_storage()
        """
        _response = self._raw_client.get_storage(request_options=request_options)
        return _response.data

    def get_server_version(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerVersionResponseDto:
        """
        Retrieve the current server version in semantic versioning (semver) format.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerVersionResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_server_version()
        """
        _response = self._raw_client.get_server_version(request_options=request_options)
        return _response.data

    def get_version_check(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VersionCheckStateResponseDto:
        """
        Retrieve information about the last time the version check ran.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionCheckStateResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_version_check()
        """
        _response = self._raw_client.get_version_check(request_options=request_options)
        return _response.data

    def get_version_history(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ServerVersionHistoryResponseDto]:
        """
        Retrieve a list of past versions the server has been on.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ServerVersionHistoryResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.server.get_version_history()
        """
        _response = self._raw_client.get_version_history(request_options=request_options)
        return _response.data


class AsyncServerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServerClient
        """
        return self._raw_client

    async def get_about_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerAboutResponseDto:
        """
        Retrieve a list of information about the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerAboutResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_about_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_about_info(request_options=request_options)
        return _response.data

    async def get_apk_links(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerApkLinksDto:
        """
        Retrieve links to the APKs for the current server version.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerApkLinksDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_apk_links()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_apk_links(request_options=request_options)
        return _response.data

    async def get_server_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerConfigDto:
        """
        Retrieve the current server configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_server_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_config(request_options=request_options)
        return _response.data

    async def get_server_features(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerFeaturesDto:
        """
        Retrieve available features supported by this server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerFeaturesDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_server_features()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_features(request_options=request_options)
        return _response.data

    async def get_server_license(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LicenseResponseDto:
        """
        Retrieve information about whether the server currently has a product key registered.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicenseResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_server_license()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_license(request_options=request_options)
        return _response.data

    async def set_server_license(
        self, *, activation_key: str, license_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LicenseResponseDto:
        """
        Validate and set the server product key if successful.

        Parameters
        ----------
        activation_key : str
            Activation key

        license_key : str
            License key (format: /^IM(SV|CL)(-[\\dA-Za-z]{4}){8}$/)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicenseResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.set_server_license(
                activation_key="activationKey",
                license_key="licenseKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_server_license(
            activation_key=activation_key, license_key=license_key, request_options=request_options
        )
        return _response.data

    async def delete_server_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the currently set server product key.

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.delete_server_license()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_server_license(request_options=request_options)
        return _response.data

    async def get_supported_media_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerMediaTypesResponseDto:
        """
        Retrieve all media types supported by the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerMediaTypesResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_supported_media_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_supported_media_types(request_options=request_options)
        return _response.data

    async def ping_server(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerPingResponse:
        """
        Pong

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerPingResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.ping_server()


        asyncio.run(main())
        """
        _response = await self._raw_client.ping_server(request_options=request_options)
        return _response.data

    async def get_server_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerStatsResponseDto:
        """
        Retrieve statistics about the entire Immich instance such as asset counts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerStatsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_server_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_statistics(request_options=request_options)
        return _response.data

    async def get_storage(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerStorageResponseDto:
        """
        Retrieve the current storage utilization information of the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerStorageResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_storage()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_storage(request_options=request_options)
        return _response.data

    async def get_server_version(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerVersionResponseDto:
        """
        Retrieve the current server version in semantic versioning (semver) format.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerVersionResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_server_version()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_server_version(request_options=request_options)
        return _response.data

    async def get_version_check(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VersionCheckStateResponseDto:
        """
        Retrieve information about the last time the version check ran.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionCheckStateResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_version_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version_check(request_options=request_options)
        return _response.data

    async def get_version_history(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ServerVersionHistoryResponseDto]:
        """
        Retrieve a list of past versions the server has been on.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ServerVersionHistoryResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.server.get_version_history()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version_history(request_options=request_options)
        return _response.data
