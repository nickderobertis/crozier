

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.versions import Versions
from ..types.versions_collection import VersionsCollection
from ..types.versions_user_created import VersionsUserCreated
from ..types.versions_user_updated import VersionsUserUpdated
from .raw_client import AsyncRawVersionsClient, RawVersionsClient
from .types.compare_content_version_response import CompareContentVersionResponse
from .types.create_content_version_response import CreateContentVersionResponse
from .types.get_content_version_response import GetContentVersionResponse
from .types.get_content_versions_response import GetContentVersionsResponse
from .types.promote_content_version_response import PromoteContentVersionResponse
from .types.save_content_version_response import SaveContentVersionResponse
from .types.update_content_version_response import UpdateContentVersionResponse
from .types.update_content_versions_response import UpdateContentVersionsResponse


OMIT = typing.cast(typing.Any, ...)


class VersionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVersionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVersionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVersionsClient
        """
        return self._raw_client

    def get_content_versions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetContentVersionsResponse:
        """
        Get all Content Versions.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetContentVersionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.get_content_versions()
        """
        _response = self._raw_client.get_content_versions(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def create_content_version(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        collection: typing.Optional[VersionsCollection] = OMIT,
        item: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        date_updated: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[VersionsUserCreated] = OMIT,
        user_updated: typing.Optional[VersionsUserUpdated] = OMIT,
        delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateContentVersionResponse:
        """
        Create multiple new Content Versions.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Primary key of the Content Version.

        key : typing.Optional[str]
            Key of the Content Version, used as the value for the "version" query parameter.

        name : typing.Optional[str]
            Descriptive name of the Content Version.

        collection : typing.Optional[VersionsCollection]
            Name of the collection the Content Version is created on.

        item : typing.Optional[str]
            The item the Content Version is created on.

        hash : typing.Optional[str]

        date_created : typing.Optional[dt.datetime]
            When the Content Version was created.

        date_updated : typing.Optional[dt.datetime]
            When the Content Version was last updated.

        user_created : typing.Optional[VersionsUserCreated]
            User that created the Content Version.

        user_updated : typing.Optional[VersionsUserUpdated]
            User that last updated the Content Version.

        delta : typing.Optional[typing.Dict[str, typing.Any]]
            The current changes compared to the main version of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateContentVersionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.create_content_version()
        """
        _response = self._raw_client.create_content_version(
            fields=fields,
            meta=meta,
            id=id,
            key=key,
            name=name,
            collection=collection,
            item=item,
            hash=hash,
            date_created=date_created,
            date_updated=date_updated,
            user_created=user_created,
            user_updated=user_updated,
            delta=delta,
            request_options=request_options,
        )
        return _response.data

    def delete_content_versions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing Content Versions.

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
        client.versions.delete_content_versions()
        """
        _response = self._raw_client.delete_content_versions(request_options=request_options)
        return _response.data

    def update_content_versions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Versions] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateContentVersionsResponse:
        """
        Update multiple Content Versions at the same time.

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

        data : typing.Optional[Versions]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateContentVersionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.update_content_versions()
        """
        _response = self._raw_client.update_content_versions(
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

    def get_content_version(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetContentVersionResponse:
        """
        Retrieve a single Content Version by unique identifier.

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
        GetContentVersionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.get_content_version(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.get_content_version(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def delete_content_version(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing Content Version.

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
        client.versions.delete_content_version(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.delete_content_version(id, request_options=request_options)
        return _response.data

    def update_content_version(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        collection: typing.Optional[VersionsCollection] = OMIT,
        item: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        date_updated: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[VersionsUserCreated] = OMIT,
        user_updated: typing.Optional[VersionsUserUpdated] = OMIT,
        delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateContentVersionResponse:
        """
        Update an existing Content Version.

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Primary key of the Content Version.

        key : typing.Optional[str]
            Key of the Content Version, used as the value for the "version" query parameter.

        name : typing.Optional[str]
            Descriptive name of the Content Version.

        collection : typing.Optional[VersionsCollection]
            Name of the collection the Content Version is created on.

        item : typing.Optional[str]
            The item the Content Version is created on.

        hash : typing.Optional[str]

        date_created : typing.Optional[dt.datetime]
            When the Content Version was created.

        date_updated : typing.Optional[dt.datetime]
            When the Content Version was last updated.

        user_created : typing.Optional[VersionsUserCreated]
            User that created the Content Version.

        user_updated : typing.Optional[VersionsUserUpdated]
            User that last updated the Content Version.

        delta : typing.Optional[typing.Dict[str, typing.Any]]
            The current changes compared to the main version of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateContentVersionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.update_content_version(
            id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.update_content_version(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            key=key,
            name=name,
            collection=collection,
            item=item,
            hash=hash,
            date_created=date_created,
            date_updated=date_updated,
            user_created=user_created,
            user_updated=user_updated,
            delta=delta,
            request_options=request_options,
        )
        return _response.data

    def save_content_version(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> SaveContentVersionResponse:
        """
        Save item changes to an existing Content Version.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SaveContentVersionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.save_content_version(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.save_content_version(id, request=request, request_options=request_options)
        return _response.data

    def compare_content_version(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CompareContentVersionResponse:
        """
        Compare an existing Content Version with the main version of the item.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompareContentVersionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.compare_content_version(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.compare_content_version(id, request_options=request_options)
        return _response.data

    def promote_content_version(
        self,
        id: str,
        *,
        main_hash: typing.Optional[str] = OMIT,
        fields: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PromoteContentVersionResponse:
        """
        Pass the current hash of the main version of the item (obtained from the `compare` endpoint) along with an optional array of field names of which the values are to be promoted (by default, all fields are selected).

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        main_hash : typing.Optional[str]
            Hash of the main version of the item to be promoted.

        fields : typing.Optional[str]
            Optional array of field names of which the values are to be promoted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PromoteContentVersionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.versions.promote_content_version(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.promote_content_version(
            id, main_hash=main_hash, fields=fields, request_options=request_options
        )
        return _response.data


class AsyncVersionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVersionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVersionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVersionsClient
        """
        return self._raw_client

    async def get_content_versions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetContentVersionsResponse:
        """
        Get all Content Versions.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetContentVersionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.get_content_versions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_content_versions(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def create_content_version(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        collection: typing.Optional[VersionsCollection] = OMIT,
        item: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        date_updated: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[VersionsUserCreated] = OMIT,
        user_updated: typing.Optional[VersionsUserUpdated] = OMIT,
        delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateContentVersionResponse:
        """
        Create multiple new Content Versions.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Primary key of the Content Version.

        key : typing.Optional[str]
            Key of the Content Version, used as the value for the "version" query parameter.

        name : typing.Optional[str]
            Descriptive name of the Content Version.

        collection : typing.Optional[VersionsCollection]
            Name of the collection the Content Version is created on.

        item : typing.Optional[str]
            The item the Content Version is created on.

        hash : typing.Optional[str]

        date_created : typing.Optional[dt.datetime]
            When the Content Version was created.

        date_updated : typing.Optional[dt.datetime]
            When the Content Version was last updated.

        user_created : typing.Optional[VersionsUserCreated]
            User that created the Content Version.

        user_updated : typing.Optional[VersionsUserUpdated]
            User that last updated the Content Version.

        delta : typing.Optional[typing.Dict[str, typing.Any]]
            The current changes compared to the main version of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateContentVersionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.create_content_version()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_content_version(
            fields=fields,
            meta=meta,
            id=id,
            key=key,
            name=name,
            collection=collection,
            item=item,
            hash=hash,
            date_created=date_created,
            date_updated=date_updated,
            user_created=user_created,
            user_updated=user_updated,
            delta=delta,
            request_options=request_options,
        )
        return _response.data

    async def delete_content_versions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing Content Versions.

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
            await client.versions.delete_content_versions()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_content_versions(request_options=request_options)
        return _response.data

    async def update_content_versions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Versions] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateContentVersionsResponse:
        """
        Update multiple Content Versions at the same time.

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

        data : typing.Optional[Versions]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateContentVersionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.update_content_versions()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_content_versions(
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

    async def get_content_version(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetContentVersionResponse:
        """
        Retrieve a single Content Version by unique identifier.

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
        GetContentVersionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.get_content_version(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_content_version(
            id, fields=fields, meta=meta, request_options=request_options
        )
        return _response.data

    async def delete_content_version(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing Content Version.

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
            await client.versions.delete_content_version(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_content_version(id, request_options=request_options)
        return _response.data

    async def update_content_version(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        collection: typing.Optional[VersionsCollection] = OMIT,
        item: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        date_updated: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[VersionsUserCreated] = OMIT,
        user_updated: typing.Optional[VersionsUserUpdated] = OMIT,
        delta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateContentVersionResponse:
        """
        Update an existing Content Version.

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Primary key of the Content Version.

        key : typing.Optional[str]
            Key of the Content Version, used as the value for the "version" query parameter.

        name : typing.Optional[str]
            Descriptive name of the Content Version.

        collection : typing.Optional[VersionsCollection]
            Name of the collection the Content Version is created on.

        item : typing.Optional[str]
            The item the Content Version is created on.

        hash : typing.Optional[str]

        date_created : typing.Optional[dt.datetime]
            When the Content Version was created.

        date_updated : typing.Optional[dt.datetime]
            When the Content Version was last updated.

        user_created : typing.Optional[VersionsUserCreated]
            User that created the Content Version.

        user_updated : typing.Optional[VersionsUserUpdated]
            User that last updated the Content Version.

        delta : typing.Optional[typing.Dict[str, typing.Any]]
            The current changes compared to the main version of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateContentVersionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.update_content_version(
                id_="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_content_version(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            key=key,
            name=name,
            collection=collection,
            item=item,
            hash=hash,
            date_created=date_created,
            date_updated=date_updated,
            user_created=user_created,
            user_updated=user_updated,
            delta=delta,
            request_options=request_options,
        )
        return _response.data

    async def save_content_version(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> SaveContentVersionResponse:
        """
        Save item changes to an existing Content Version.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SaveContentVersionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.save_content_version(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_content_version(id, request=request, request_options=request_options)
        return _response.data

    async def compare_content_version(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CompareContentVersionResponse:
        """
        Compare an existing Content Version with the main version of the item.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompareContentVersionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.compare_content_version(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compare_content_version(id, request_options=request_options)
        return _response.data

    async def promote_content_version(
        self,
        id: str,
        *,
        main_hash: typing.Optional[str] = OMIT,
        fields: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PromoteContentVersionResponse:
        """
        Pass the current hash of the main version of the item (obtained from the `compare` endpoint) along with an optional array of field names of which the values are to be promoted (by default, all fields are selected).

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        main_hash : typing.Optional[str]
            Hash of the main version of the item to be promoted.

        fields : typing.Optional[str]
            Optional array of field names of which the values are to be promoted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PromoteContentVersionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.versions.promote_content_version(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.promote_content_version(
            id, main_hash=main_hash, fields=fields, request_options=request_options
        )
        return _response.data
