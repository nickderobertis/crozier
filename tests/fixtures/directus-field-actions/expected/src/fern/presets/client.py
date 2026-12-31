

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPresetsClient, RawPresetsClient
from .types.create_preset_request_filters_item import CreatePresetRequestFiltersItem
from .types.create_preset_response import CreatePresetResponse
from .types.get_preset_response import GetPresetResponse
from .types.get_presets_response import GetPresetsResponse
from .types.update_preset_request_filters_item import UpdatePresetRequestFiltersItem
from .types.update_preset_response import UpdatePresetResponse
from .types.update_presets_request_data import UpdatePresetsRequestData
from .types.update_presets_response import UpdatePresetsResponse


OMIT = typing.cast(typing.Any, ...)


class PresetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPresetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPresetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPresetsClient
        """
        return self._raw_client

    def get_presets(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPresetsResponse:
        """
        List the presets.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPresetsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.presets.get_presets()
        """
        _response = self._raw_client.get_presets(
            fields=fields,
            limit=limit,
            offset=offset,
            page=page,
            sort=sort,
            filter=filter,
            search=search,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    def create_preset(
        self,
        *,
        collection: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        search: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Sequence[CreatePresetRequestFiltersItem]] = OMIT,
        layout: typing.Optional[str] = OMIT,
        layout_query: typing.Optional[str] = OMIT,
        layout_options: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePresetResponse:
        """
        Create a new preset.

        Parameters
        ----------
        collection : str
            What collection this collection preset is used for.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        title : typing.Optional[str]
            Name for the bookmark. If this is set, the collection preset will be considered to be a bookmark.

        role : typing.Optional[str]
            The unique identifier of a role in the platform. If user is null, this will be used to apply the collection preset or bookmark for all users in the role.

        search : typing.Optional[str]
            What the user searched for in search/filter in the header bar.

        filters : typing.Optional[typing.Sequence[CreatePresetRequestFiltersItem]]

        layout : typing.Optional[str]
            Name of the view type that is used.

        layout_query : typing.Optional[str]
            Layout query that's saved per layout type. Controls what data is fetched on load. These follow the same format as the JS SDK parameters.

        layout_options : typing.Optional[str]
            Options of the views. The properties in here are controlled by the layout.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePresetResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.presets.create_preset(
            collection="articles",
        )
        """
        _response = self._raw_client.create_preset(
            collection=collection,
            fields=fields,
            meta=meta,
            title=title,
            role=role,
            search=search,
            filters=filters,
            layout=layout,
            layout_query=layout_query,
            layout_options=layout_options,
            request_options=request_options,
        )
        return _response.data

    def delete_presets(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing presets.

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
        )
        client.presets.delete_presets()
        """
        _response = self._raw_client.delete_presets(request_options=request_options)
        return _response.data

    def update_presets(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        data: typing.Optional[UpdatePresetsRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePresetsResponse:
        """
        Update multiple presets at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        keys : typing.Optional[typing.Sequence[str]]

        data : typing.Optional[UpdatePresetsRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePresetsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.presets.update_presets()
        """
        _response = self._raw_client.update_presets(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            keys=keys,
            data=data,
            request_options=request_options,
        )
        return _response.data

    def get_preset(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPresetResponse:
        """
        Retrieve a single preset by unique identifier.

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPresetResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.presets.get_preset(
            id=1,
        )
        """
        _response = self._raw_client.get_preset(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def delete_preset(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing preset.

        Parameters
        ----------
        id : int
            Index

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
        )
        client.presets.delete_preset(
            id=1,
        )
        """
        _response = self._raw_client.delete_preset(id, request_options=request_options)
        return _response.data

    def update_preset(
        self,
        id: int,
        *,
        collection: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        role: typing.Optional[int] = OMIT,
        search_query: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Sequence[UpdatePresetRequestFiltersItem]] = OMIT,
        view_type: typing.Optional[str] = OMIT,
        view_query: typing.Optional[str] = OMIT,
        view_options: typing.Optional[str] = OMIT,
        translation: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePresetResponse:
        """
        Update an existing preset.

        Parameters
        ----------
        id : int
            Index

        collection : str
            What collection this collection preset is used for.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        title : typing.Optional[str]
            Name for the bookmark. If this is set, the collection preset will be considered to be a bookmark.

        role : typing.Optional[int]
            The unique identifier of a role in the platform. If user is null, this will be used to apply the collection preset or bookmark for all users in the role.

        search_query : typing.Optional[str]
            What the user searched for in search/filter in the header bar.

        filters : typing.Optional[typing.Sequence[UpdatePresetRequestFiltersItem]]

        view_type : typing.Optional[str]
            Name of the view type that is used. Defaults to tabular.

        view_query : typing.Optional[str]
            View query that's saved per view type. Controls what data is fetched on load. These follow the same format as the JS SDK parameters.

        view_options : typing.Optional[str]
            Options of the views. The properties in here are controlled by the layout.

        translation : typing.Optional[typing.Dict[str, typing.Any]]
            Key value pair of language-translation. Can be used to translate the bookmark title in multiple languages.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePresetResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.presets.update_preset(
            id=1,
            collection="articles",
        )
        """
        _response = self._raw_client.update_preset(
            id,
            collection=collection,
            fields=fields,
            meta=meta,
            title=title,
            role=role,
            search_query=search_query,
            filters=filters,
            view_type=view_type,
            view_query=view_query,
            view_options=view_options,
            translation=translation,
            request_options=request_options,
        )
        return _response.data


class AsyncPresetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPresetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPresetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPresetsClient
        """
        return self._raw_client

    async def get_presets(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPresetsResponse:
        """
        List the presets.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPresetsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.presets.get_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_presets(
            fields=fields,
            limit=limit,
            offset=offset,
            page=page,
            sort=sort,
            filter=filter,
            search=search,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    async def create_preset(
        self,
        *,
        collection: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        search: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Sequence[CreatePresetRequestFiltersItem]] = OMIT,
        layout: typing.Optional[str] = OMIT,
        layout_query: typing.Optional[str] = OMIT,
        layout_options: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePresetResponse:
        """
        Create a new preset.

        Parameters
        ----------
        collection : str
            What collection this collection preset is used for.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        title : typing.Optional[str]
            Name for the bookmark. If this is set, the collection preset will be considered to be a bookmark.

        role : typing.Optional[str]
            The unique identifier of a role in the platform. If user is null, this will be used to apply the collection preset or bookmark for all users in the role.

        search : typing.Optional[str]
            What the user searched for in search/filter in the header bar.

        filters : typing.Optional[typing.Sequence[CreatePresetRequestFiltersItem]]

        layout : typing.Optional[str]
            Name of the view type that is used.

        layout_query : typing.Optional[str]
            Layout query that's saved per layout type. Controls what data is fetched on load. These follow the same format as the JS SDK parameters.

        layout_options : typing.Optional[str]
            Options of the views. The properties in here are controlled by the layout.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePresetResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.presets.create_preset(
                collection="articles",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_preset(
            collection=collection,
            fields=fields,
            meta=meta,
            title=title,
            role=role,
            search=search,
            filters=filters,
            layout=layout,
            layout_query=layout_query,
            layout_options=layout_options,
            request_options=request_options,
        )
        return _response.data

    async def delete_presets(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing presets.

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
        )


        async def main() -> None:
            await client.presets.delete_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_presets(request_options=request_options)
        return _response.data

    async def update_presets(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        data: typing.Optional[UpdatePresetsRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePresetsResponse:
        """
        Update multiple presets at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        keys : typing.Optional[typing.Sequence[str]]

        data : typing.Optional[UpdatePresetsRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePresetsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.presets.update_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_presets(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            keys=keys,
            data=data,
            request_options=request_options,
        )
        return _response.data

    async def get_preset(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPresetResponse:
        """
        Retrieve a single preset by unique identifier.

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPresetResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.presets.get_preset(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_preset(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    async def delete_preset(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing preset.

        Parameters
        ----------
        id : int
            Index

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
        )


        async def main() -> None:
            await client.presets.delete_preset(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_preset(id, request_options=request_options)
        return _response.data

    async def update_preset(
        self,
        id: int,
        *,
        collection: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        title: typing.Optional[str] = OMIT,
        role: typing.Optional[int] = OMIT,
        search_query: typing.Optional[str] = OMIT,
        filters: typing.Optional[typing.Sequence[UpdatePresetRequestFiltersItem]] = OMIT,
        view_type: typing.Optional[str] = OMIT,
        view_query: typing.Optional[str] = OMIT,
        view_options: typing.Optional[str] = OMIT,
        translation: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePresetResponse:
        """
        Update an existing preset.

        Parameters
        ----------
        id : int
            Index

        collection : str
            What collection this collection preset is used for.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        title : typing.Optional[str]
            Name for the bookmark. If this is set, the collection preset will be considered to be a bookmark.

        role : typing.Optional[int]
            The unique identifier of a role in the platform. If user is null, this will be used to apply the collection preset or bookmark for all users in the role.

        search_query : typing.Optional[str]
            What the user searched for in search/filter in the header bar.

        filters : typing.Optional[typing.Sequence[UpdatePresetRequestFiltersItem]]

        view_type : typing.Optional[str]
            Name of the view type that is used. Defaults to tabular.

        view_query : typing.Optional[str]
            View query that's saved per view type. Controls what data is fetched on load. These follow the same format as the JS SDK parameters.

        view_options : typing.Optional[str]
            Options of the views. The properties in here are controlled by the layout.

        translation : typing.Optional[typing.Dict[str, typing.Any]]
            Key value pair of language-translation. Can be used to translate the bookmark title in multiple languages.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePresetResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.presets.update_preset(
                id=1,
                collection="articles",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_preset(
            id,
            collection=collection,
            fields=fields,
            meta=meta,
            title=title,
            role=role,
            search_query=search_query,
            filters=filters,
            view_type=view_type,
            view_query=view_query,
            view_options=view_options,
            translation=translation,
            request_options=request_options,
        )
        return _response.data
