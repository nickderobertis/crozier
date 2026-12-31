

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_response import BaseResponse
from ..types.store_app_author_type import StoreAppAuthorType
from .raw_client import AsyncRawAppStoreMethodsClient, RawAppStoreMethodsClient
from .types.app_store_list_response import AppStoreListResponse
from .types.category_list_response import CategoryListResponse
from .types.compose_app_main_stable_tag_response import ComposeAppMainStableTagResponse
from .types.compose_app_response import ComposeAppResponse
from .types.compose_app_service_stable_tag_response import ComposeAppServiceStableTagResponse
from .types.compose_app_store_info_list_response import ComposeAppStoreInfoListResponse
from .types.compose_app_store_info_response import ComposeAppStoreInfoResponse
from .types.upgradable_app_list_response import UpgradableAppListResponse


class AppStoreMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppStoreMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppStoreMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppStoreMethodsClient
        """
        return self._raw_client

    def app_store_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> AppStoreListResponse:
        """
        (TODO)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppStoreListResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.app_store_list()
        """
        _response = self._raw_client.app_store_list(request_options=request_options)
        return _response.data

    def register_app_store(
        self, *, url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        (TODO)

        Parameters
        ----------
        url : typing.Optional[str]
            URL of the app store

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
        client.app_store_methods.register_app_store(
            url="https://github.com/dappster-io/DappsterOS-AppStore",
        )
        """
        _response = self._raw_client.register_app_store(url=url, request_options=request_options)
        return _response.data

    def unregister_app_store(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> BaseResponse:
        """
        (TODO)

        Parameters
        ----------
        id : int
            ID of the app store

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
        client.app_store_methods.unregister_app_store(
            id=0,
        )
        """
        _response = self._raw_client.unregister_app_store(id, request_options=request_options)
        return _response.data

    def category_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> CategoryListResponse:
        """
        (TODO)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CategoryListResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.category_list()
        """
        _response = self._raw_client.category_list(request_options=request_options)
        return _response.data

    def compose_app_store_info_list(
        self,
        *,
        category: typing.Optional[str] = None,
        author_type: typing.Optional[StoreAppAuthorType] = None,
        recommend: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComposeAppStoreInfoListResponse:
        """
        Get lists of StoreInfo of all compose apps from AppStore.

        Parameters
        ----------
        category : typing.Optional[str]
            Category of the store app

        author_type : typing.Optional[StoreAppAuthorType]
            Author type of the store app

        recommend : typing.Optional[bool]
            The store app is recommended

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppStoreInfoListResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.compose_app_store_info_list(
            category="chat",
        )
        """
        _response = self._raw_client.compose_app_store_info_list(
            category=category, author_type=author_type, recommend=recommend, request_options=request_options
        )
        return _response.data

    def upgradable_app_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UpgradableAppListResponse:
        """
        (TODO)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpgradableAppListResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.upgradable_app_list()
        """
        _response = self._raw_client.upgradable_app_list(request_options=request_options)
        return _response.data

    def compose_app_store_info(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppStoreInfoResponse:
        """
        Get StoreInfo of specific compose app.

        > A compose app contains one or more container `apps`. One of the `apps` is the `main` of this compose app, whereas others are dependency `apps`.

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppStoreInfoResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.compose_app_store_info(
            id="syncthing",
        )
        """
        _response = self._raw_client.compose_app_store_info(id, request_options=request_options)
        return _response.data

    def compose_app_main_stable_tag(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppMainStableTagResponse:
        """
        Get stable version(Official Store Tag) of main service of specific compose app.

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppMainStableTagResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.compose_app_main_stable_tag(
            id="syncthing",
        )
        """
        _response = self._raw_client.compose_app_main_stable_tag(id, request_options=request_options)
        return _response.data

    def compose_app_service_stable_tag(
        self, id: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppServiceStableTagResponse:
        """
        Get stable version(Official Store Tag) of main service of specific compose app.

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        service_name : str
            Service name of the compose app

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppServiceStableTagResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.compose_app_service_stable_tag(
            id="syncthing",
            service_name="serviceName",
        )
        """
        _response = self._raw_client.compose_app_service_stable_tag(id, service_name, request_options=request_options)
        return _response.data

    def compose_app(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ComposeAppResponse:
        """
        Accept both `application/json` and `application/yaml` content type for the `Accept` header in the HTTP request.

        If the `Accept` header is set to `application/yaml`, the response will be the original `docker-compose.yml` content that follows [Compose Specification](https://compose-spec.io).

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.app_store_methods.compose_app(
            id="syncthing",
        )
        """
        _response = self._raw_client.compose_app(id, request_options=request_options)
        return _response.data

    def register_app_store_sync(
        self, *, url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        (TODO)

        Parameters
        ----------
        url : typing.Optional[str]
            URL of the app store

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
        client.app_store_methods.register_app_store_sync(
            url="https://github.com/dappster-io/DappsterOS-AppStore",
        )
        """
        _response = self._raw_client.register_app_store_sync(url=url, request_options=request_options)
        return _response.data


class AsyncAppStoreMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppStoreMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppStoreMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppStoreMethodsClient
        """
        return self._raw_client

    async def app_store_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> AppStoreListResponse:
        """
        (TODO)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppStoreListResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.app_store_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.app_store_list(request_options=request_options)
        return _response.data

    async def register_app_store(
        self, *, url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        (TODO)

        Parameters
        ----------
        url : typing.Optional[str]
            URL of the app store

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
            await client.app_store_methods.register_app_store(
                url="https://github.com/dappster-io/DappsterOS-AppStore",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_app_store(url=url, request_options=request_options)
        return _response.data

    async def unregister_app_store(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        (TODO)

        Parameters
        ----------
        id : int
            ID of the app store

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
            await client.app_store_methods.unregister_app_store(
                id=0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unregister_app_store(id, request_options=request_options)
        return _response.data

    async def category_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> CategoryListResponse:
        """
        (TODO)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CategoryListResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.category_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.category_list(request_options=request_options)
        return _response.data

    async def compose_app_store_info_list(
        self,
        *,
        category: typing.Optional[str] = None,
        author_type: typing.Optional[StoreAppAuthorType] = None,
        recommend: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComposeAppStoreInfoListResponse:
        """
        Get lists of StoreInfo of all compose apps from AppStore.

        Parameters
        ----------
        category : typing.Optional[str]
            Category of the store app

        author_type : typing.Optional[StoreAppAuthorType]
            Author type of the store app

        recommend : typing.Optional[bool]
            The store app is recommended

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppStoreInfoListResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.compose_app_store_info_list(
                category="chat",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compose_app_store_info_list(
            category=category, author_type=author_type, recommend=recommend, request_options=request_options
        )
        return _response.data

    async def upgradable_app_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UpgradableAppListResponse:
        """
        (TODO)

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpgradableAppListResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.upgradable_app_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.upgradable_app_list(request_options=request_options)
        return _response.data

    async def compose_app_store_info(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppStoreInfoResponse:
        """
        Get StoreInfo of specific compose app.

        > A compose app contains one or more container `apps`. One of the `apps` is the `main` of this compose app, whereas others are dependency `apps`.

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppStoreInfoResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.compose_app_store_info(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compose_app_store_info(id, request_options=request_options)
        return _response.data

    async def compose_app_main_stable_tag(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppMainStableTagResponse:
        """
        Get stable version(Official Store Tag) of main service of specific compose app.

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppMainStableTagResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.compose_app_main_stable_tag(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compose_app_main_stable_tag(id, request_options=request_options)
        return _response.data

    async def compose_app_service_stable_tag(
        self, id: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppServiceStableTagResponse:
        """
        Get stable version(Official Store Tag) of main service of specific compose app.

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        service_name : str
            Service name of the compose app

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppServiceStableTagResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.compose_app_service_stable_tag(
                id="syncthing",
                service_name="serviceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compose_app_service_stable_tag(
            id, service_name, request_options=request_options
        )
        return _response.data

    async def compose_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppResponse:
        """
        Accept both `application/json` and `application/yaml` content type for the `Accept` header in the HTTP request.

        If the `Accept` header is set to `application/yaml`, the response will be the original `docker-compose.yml` content that follows [Compose Specification](https://compose-spec.io).

        Parameters
        ----------
        id : str
            Store app ID of a compose app (unique across all app stores)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.app_store_methods.compose_app(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compose_app(id, request_options=request_options)
        return _response.data

    async def register_app_store_sync(
        self, *, url: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        (TODO)

        Parameters
        ----------
        url : typing.Optional[str]
            URL of the app store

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
            await client.app_store_methods.register_app_store_sync(
                url="https://github.com/dappster-io/DappsterOS-AppStore",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_app_store_sync(url=url, request_options=request_options)
        return _response.data
