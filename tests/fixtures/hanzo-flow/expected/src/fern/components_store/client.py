

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_component_response import CreateComponentResponse
from ..types.download_component_response import DownloadComponentResponse
from ..types.list_component_response_model import ListComponentResponseModel
from ..types.tag_response import TagResponse
from ..types.users_likes_response import UsersLikesResponse
from .raw_client import AsyncRawComponentsStoreClient, RawComponentsStoreClient


OMIT = typing.cast(typing.Any, ...)


class ComponentsStoreClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawComponentsStoreClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawComponentsStoreClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawComponentsStoreClient
        """
        return self._raw_client

    def check_if_store_is_enabled(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.check_if_store_is_enabled()
        """
        _response = self._raw_client.check_if_store_is_enabled(request_options=request_options)
        return _response.data

    def check_if_store_has_api_key(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.check_if_store_has_api_key()
        """
        _response = self._raw_client.check_if_store_has_api_key(request_options=request_options)
        return _response.data

    def get_components(
        self,
        *,
        component_id: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        private: typing.Optional[bool] = None,
        is_component: typing.Optional[bool] = None,
        tags: typing.Optional[typing.Sequence[str]] = None,
        sort: typing.Optional[typing.Sequence[str]] = None,
        liked: typing.Optional[bool] = None,
        filter_by_user: typing.Optional[bool] = None,
        fields: typing.Optional[typing.Sequence[str]] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListComponentResponseModel:
        """
        Parameters
        ----------
        component_id : typing.Optional[str]

        search : typing.Optional[str]

        private : typing.Optional[bool]

        is_component : typing.Optional[bool]

        tags : typing.Optional[typing.Sequence[str]]

        sort : typing.Optional[typing.Sequence[str]]

        liked : typing.Optional[bool]

        filter_by_user : typing.Optional[bool]

        fields : typing.Optional[typing.Sequence[str]]

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListComponentResponseModel
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.get_components()
        """
        _response = self._raw_client.get_components(
            component_id=component_id,
            search=search,
            private=private,
            is_component=is_component,
            tags=tags,
            sort=sort,
            liked=liked,
            filter_by_user=filter_by_user,
            fields=fields,
            page=page,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def share_component(
        self,
        *,
        name: str,
        data: typing.Dict[str, typing.Any],
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        parent: typing.Optional[str] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        last_tested_version: typing.Optional[str] = OMIT,
        private: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateComponentResponse:
        """
        Parameters
        ----------
        name : str

        data : typing.Dict[str, typing.Any]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        parent : typing.Optional[str]

        is_component : typing.Optional[bool]

        last_tested_version : typing.Optional[str]

        private : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateComponentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.share_component(
            name="name",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.share_component(
            name=name,
            data=data,
            description=description,
            tags=tags,
            parent=parent,
            is_component=is_component,
            last_tested_version=last_tested_version,
            private=private,
            request_options=request_options,
        )
        return _response.data

    def download_component(
        self, component_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DownloadComponentResponse:
        """
        Parameters
        ----------
        component_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadComponentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.download_component(
            component_id="component_id",
        )
        """
        _response = self._raw_client.download_component(component_id, request_options=request_options)
        return _response.data

    def update_shared_component(
        self,
        component_id: str,
        *,
        name: str,
        data: typing.Dict[str, typing.Any],
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        parent: typing.Optional[str] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        last_tested_version: typing.Optional[str] = OMIT,
        private: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateComponentResponse:
        """
        Parameters
        ----------
        component_id : str

        name : str

        data : typing.Dict[str, typing.Any]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        parent : typing.Optional[str]

        is_component : typing.Optional[bool]

        last_tested_version : typing.Optional[str]

        private : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateComponentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.update_shared_component(
            component_id="component_id",
            name="name",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.update_shared_component(
            component_id,
            name=name,
            data=data,
            description=description,
            tags=tags,
            parent=parent,
            is_component=is_component,
            last_tested_version=last_tested_version,
            private=private,
            request_options=request_options,
        )
        return _response.data

    def get_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TagResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.get_tags()
        """
        _response = self._raw_client.get_tags(request_options=request_options)
        return _response.data

    def get_list_of_components_liked_by_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UsersLikesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UsersLikesResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.get_list_of_components_liked_by_user()
        """
        _response = self._raw_client.get_list_of_components_liked_by_user(request_options=request_options)
        return _response.data

    def like_component(
        self, component_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UsersLikesResponse:
        """
        Parameters
        ----------
        component_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersLikesResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components_store.like_component(
            component_id="component_id",
        )
        """
        _response = self._raw_client.like_component(component_id, request_options=request_options)
        return _response.data


class AsyncComponentsStoreClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawComponentsStoreClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawComponentsStoreClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawComponentsStoreClient
        """
        return self._raw_client

    async def check_if_store_is_enabled(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.check_if_store_is_enabled()


        asyncio.run(main())
        """
        _response = await self._raw_client.check_if_store_is_enabled(request_options=request_options)
        return _response.data

    async def check_if_store_has_api_key(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.check_if_store_has_api_key()


        asyncio.run(main())
        """
        _response = await self._raw_client.check_if_store_has_api_key(request_options=request_options)
        return _response.data

    async def get_components(
        self,
        *,
        component_id: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        private: typing.Optional[bool] = None,
        is_component: typing.Optional[bool] = None,
        tags: typing.Optional[typing.Sequence[str]] = None,
        sort: typing.Optional[typing.Sequence[str]] = None,
        liked: typing.Optional[bool] = None,
        filter_by_user: typing.Optional[bool] = None,
        fields: typing.Optional[typing.Sequence[str]] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListComponentResponseModel:
        """
        Parameters
        ----------
        component_id : typing.Optional[str]

        search : typing.Optional[str]

        private : typing.Optional[bool]

        is_component : typing.Optional[bool]

        tags : typing.Optional[typing.Sequence[str]]

        sort : typing.Optional[typing.Sequence[str]]

        liked : typing.Optional[bool]

        filter_by_user : typing.Optional[bool]

        fields : typing.Optional[typing.Sequence[str]]

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListComponentResponseModel
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.get_components()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_components(
            component_id=component_id,
            search=search,
            private=private,
            is_component=is_component,
            tags=tags,
            sort=sort,
            liked=liked,
            filter_by_user=filter_by_user,
            fields=fields,
            page=page,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def share_component(
        self,
        *,
        name: str,
        data: typing.Dict[str, typing.Any],
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        parent: typing.Optional[str] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        last_tested_version: typing.Optional[str] = OMIT,
        private: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateComponentResponse:
        """
        Parameters
        ----------
        name : str

        data : typing.Dict[str, typing.Any]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        parent : typing.Optional[str]

        is_component : typing.Optional[bool]

        last_tested_version : typing.Optional[str]

        private : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateComponentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.share_component(
                name="name",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.share_component(
            name=name,
            data=data,
            description=description,
            tags=tags,
            parent=parent,
            is_component=is_component,
            last_tested_version=last_tested_version,
            private=private,
            request_options=request_options,
        )
        return _response.data

    async def download_component(
        self, component_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DownloadComponentResponse:
        """
        Parameters
        ----------
        component_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadComponentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.download_component(
                component_id="component_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_component(component_id, request_options=request_options)
        return _response.data

    async def update_shared_component(
        self,
        component_id: str,
        *,
        name: str,
        data: typing.Dict[str, typing.Any],
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        parent: typing.Optional[str] = OMIT,
        is_component: typing.Optional[bool] = OMIT,
        last_tested_version: typing.Optional[str] = OMIT,
        private: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateComponentResponse:
        """
        Parameters
        ----------
        component_id : str

        name : str

        data : typing.Dict[str, typing.Any]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        parent : typing.Optional[str]

        is_component : typing.Optional[bool]

        last_tested_version : typing.Optional[str]

        private : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateComponentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.update_shared_component(
                component_id="component_id",
                name="name",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_shared_component(
            component_id,
            name=name,
            data=data,
            description=description,
            tags=tags,
            parent=parent,
            is_component=is_component,
            last_tested_version=last_tested_version,
            private=private,
            request_options=request_options,
        )
        return _response.data

    async def get_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TagResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.get_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tags(request_options=request_options)
        return _response.data

    async def get_list_of_components_liked_by_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UsersLikesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UsersLikesResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.get_list_of_components_liked_by_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_list_of_components_liked_by_user(request_options=request_options)
        return _response.data

    async def like_component(
        self, component_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UsersLikesResponse:
        """
        Parameters
        ----------
        component_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersLikesResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components_store.like_component(
                component_id="component_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.like_component(component_id, request_options=request_options)
        return _response.data
