

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawFoldersClient, RawFoldersClient
from .types.create_folder_response import CreateFolderResponse
from .types.get_folder_response import GetFolderResponse
from .types.get_folders_response import GetFoldersResponse
from .types.update_folder_response import UpdateFolderResponse
from .types.update_folders_request_data import UpdateFoldersRequestData
from .types.update_folders_response import UpdateFoldersResponse


OMIT = typing.cast(typing.Any, ...)


class FoldersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFoldersClient
        """
        return self._raw_client

    def get_folders(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFoldersResponse:
        """
        List the folders.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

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
        GetFoldersResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.get_folders()
        """
        _response = self._raw_client.get_folders(
            fields=fields,
            limit=limit,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    def create_folder(
        self,
        *,
        name: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        parent: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateFolderResponse:
        """
        Create a new folder.

        Parameters
        ----------
        name : str
            Name of the folder.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        parent : typing.Optional[int]
            Unique identifier of the parent folder. This allows for nested folders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFolderResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.create_folder(
            name="Amsterdam",
        )
        """
        _response = self._raw_client.create_folder(
            name=name, fields=fields, meta=meta, parent=parent, request_options=request_options
        )
        return _response.data

    def delete_folders(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing folders.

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
        client.folders.delete_folders()
        """
        _response = self._raw_client.delete_folders(request_options=request_options)
        return _response.data

    def update_folders(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[UpdateFoldersRequestData] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFoldersResponse:
        """
        Update multiple folders at the same time.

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

        data : typing.Optional[UpdateFoldersRequestData]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFoldersResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.update_folders()
        """
        _response = self._raw_client.update_folders(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    def get_folder(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFolderResponse:
        """
        Retrieve a single folder by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFolderResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.get_folder(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.get_folder(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def delete_folder(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing folder

        Parameters
        ----------
        id : str
            Unique identifier for the object.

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
        client.folders.delete_folder(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.delete_folder(id, request_options=request_options)
        return _response.data

    def update_folder(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        parent: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFolderResponse:
        """
        Update an existing folder

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        name : typing.Optional[str]
            Name of the folder. Can't be null or empty.

        parent : typing.Optional[int]
            Unique identifier of the parent folder. This allows for nested folders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFolderResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.folders.update_folder(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.update_folder(
            id, fields=fields, meta=meta, name=name, parent=parent, request_options=request_options
        )
        return _response.data


class AsyncFoldersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFoldersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFoldersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFoldersClient
        """
        return self._raw_client

    async def get_folders(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFoldersResponse:
        """
        List the folders.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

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
        GetFoldersResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.get_folders()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_folders(
            fields=fields,
            limit=limit,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    async def create_folder(
        self,
        *,
        name: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        parent: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateFolderResponse:
        """
        Create a new folder.

        Parameters
        ----------
        name : str
            Name of the folder.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        parent : typing.Optional[int]
            Unique identifier of the parent folder. This allows for nested folders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFolderResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.create_folder(
                name="Amsterdam",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_folder(
            name=name, fields=fields, meta=meta, parent=parent, request_options=request_options
        )
        return _response.data

    async def delete_folders(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing folders.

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
            await client.folders.delete_folders()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_folders(request_options=request_options)
        return _response.data

    async def update_folders(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[UpdateFoldersRequestData] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFoldersResponse:
        """
        Update multiple folders at the same time.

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

        data : typing.Optional[UpdateFoldersRequestData]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFoldersResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.update_folders()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_folders(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    async def get_folder(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFolderResponse:
        """
        Retrieve a single folder by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFolderResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.get_folder(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_folder(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    async def delete_folder(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing folder

        Parameters
        ----------
        id : str
            Unique identifier for the object.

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
            await client.folders.delete_folder(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_folder(id, request_options=request_options)
        return _response.data

    async def update_folder(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        parent: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFolderResponse:
        """
        Update an existing folder

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        name : typing.Optional[str]
            Name of the folder. Can't be null or empty.

        parent : typing.Optional[int]
            Unique identifier of the parent folder. This allows for nested folders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFolderResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.folders.update_folder(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_folder(
            id, fields=fields, meta=meta, name=name, parent=parent, request_options=request_options
        )
        return _response.data
