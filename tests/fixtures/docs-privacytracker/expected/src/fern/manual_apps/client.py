

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.manual_app import ManualApp
from .raw_client import AsyncRawManualAppsClient, RawManualAppsClient
from .types.get_api_manual_apps_response import GetApiManualAppsResponse


OMIT = typing.cast(typing.Any, ...)


class ManualAppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManualAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManualAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManualAppsClient
        """
        return self._raw_client

    def list_manually_tracked_apps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiManualAppsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiManualAppsResponse
            Manual app list.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.manual_apps.list_manually_tracked_apps()
        """
        _response = self._raw_client.list_manually_tracked_apps(request_options=request_options)
        return _response.data

    def create_a_manually_tracked_app(
        self,
        *,
        id: str,
        name: str,
        url: typing.Optional[str] = OMIT,
        privacy_policy_url: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManualApp:
        """
        Parameters
        ----------
        id : str
            Locally-generated identifier (UUID).

        name : str

        url : typing.Optional[str]

        privacy_policy_url : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManualApp
            Created.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.manual_apps.create_a_manually_tracked_app(
            id="3d6f0c8c-9b6e-4a78-9c3d-1d5b9c8e3a02",
            name="name",
        )
        """
        _response = self._raw_client.create_a_manually_tracked_app(
            id=id,
            name=name,
            url=url,
            privacy_policy_url=privacy_policy_url,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    def get_api_manual_apps_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ManualApp:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManualApp
            Manual app detail.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.manual_apps.get_api_manual_apps_id(
            id="id",
        )
        """
        _response = self._raw_client.get_api_manual_apps_id(id, request_options=request_options)
        return _response.data

    def update_a_manual_app(
        self,
        id_: str,
        *,
        id: str,
        name: str,
        url: typing.Optional[str] = OMIT,
        privacy_policy_url: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : str
            Locally-generated identifier (UUID).

        name : str

        url : typing.Optional[str]

        privacy_policy_url : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.manual_apps.update_a_manual_app(
            id_="id",
            id="3d6f0c8c-9b6e-4a78-9c3d-1d5b9c8e3a02",
            name="name",
        )
        """
        _response = self._raw_client.update_a_manual_app(
            id_,
            id=id,
            name=name,
            url=url,
            privacy_policy_url=privacy_policy_url,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    def delete_a_manual_app(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.manual_apps.delete_a_manual_app(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_manual_app(id, request_options=request_options)
        return _response.data

    def re_scrape_a_manual_apps_policy_url(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.manual_apps.re_scrape_a_manual_apps_policy_url(
            id="id",
        )
        """
        _response = self._raw_client.re_scrape_a_manual_apps_policy_url(id, request_options=request_options)
        return _response.data


class AsyncManualAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManualAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManualAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManualAppsClient
        """
        return self._raw_client

    async def list_manually_tracked_apps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiManualAppsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiManualAppsResponse
            Manual app list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.manual_apps.list_manually_tracked_apps()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_manually_tracked_apps(request_options=request_options)
        return _response.data

    async def create_a_manually_tracked_app(
        self,
        *,
        id: str,
        name: str,
        url: typing.Optional[str] = OMIT,
        privacy_policy_url: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManualApp:
        """
        Parameters
        ----------
        id : str
            Locally-generated identifier (UUID).

        name : str

        url : typing.Optional[str]

        privacy_policy_url : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManualApp
            Created.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.manual_apps.create_a_manually_tracked_app(
                id="3d6f0c8c-9b6e-4a78-9c3d-1d5b9c8e3a02",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_manually_tracked_app(
            id=id,
            name=name,
            url=url,
            privacy_policy_url=privacy_policy_url,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    async def get_api_manual_apps_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManualApp:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManualApp
            Manual app detail.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.manual_apps.get_api_manual_apps_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_manual_apps_id(id, request_options=request_options)
        return _response.data

    async def update_a_manual_app(
        self,
        id_: str,
        *,
        id: str,
        name: str,
        url: typing.Optional[str] = OMIT,
        privacy_policy_url: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : str
            Locally-generated identifier (UUID).

        name : str

        url : typing.Optional[str]

        privacy_policy_url : typing.Optional[str]

        notes : typing.Optional[str]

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.manual_apps.update_a_manual_app(
                id_="id",
                id="3d6f0c8c-9b6e-4a78-9c3d-1d5b9c8e3a02",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_manual_app(
            id_,
            id=id,
            name=name,
            url=url,
            privacy_policy_url=privacy_policy_url,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_manual_app(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.manual_apps.delete_a_manual_app(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_manual_app(id, request_options=request_options)
        return _response.data

    async def re_scrape_a_manual_apps_policy_url(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.manual_apps.re_scrape_a_manual_apps_policy_url(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.re_scrape_a_manual_apps_policy_url(id, request_options=request_options)
        return _response.data
