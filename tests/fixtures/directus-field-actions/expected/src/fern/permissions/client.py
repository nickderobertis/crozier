

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPermissionsClient, RawPermissionsClient
from .types.create_permission_request_comment import CreatePermissionRequestComment
from .types.create_permission_request_create import CreatePermissionRequestCreate
from .types.create_permission_request_delete import CreatePermissionRequestDelete
from .types.create_permission_request_explain import CreatePermissionRequestExplain
from .types.create_permission_request_read import CreatePermissionRequestRead
from .types.create_permission_request_update import CreatePermissionRequestUpdate
from .types.create_permission_response import CreatePermissionResponse
from .types.get_my_permissions_response import GetMyPermissionsResponse
from .types.get_permission_response import GetPermissionResponse
from .types.get_permissions_response import GetPermissionsResponse
from .types.update_permission_request_comment import UpdatePermissionRequestComment
from .types.update_permission_request_create import UpdatePermissionRequestCreate
from .types.update_permission_request_delete import UpdatePermissionRequestDelete
from .types.update_permission_request_explain import UpdatePermissionRequestExplain
from .types.update_permission_request_read import UpdatePermissionRequestRead
from .types.update_permission_request_update import UpdatePermissionRequestUpdate
from .types.update_permission_response import UpdatePermissionResponse
from .types.update_permissions_request_data import UpdatePermissionsRequestData
from .types.update_permissions_response import UpdatePermissionsResponse


OMIT = typing.cast(typing.Any, ...)


class PermissionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPermissionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPermissionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPermissionsClient
        """
        return self._raw_client

    def get_permissions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPermissionsResponse:
        """
        List all permissions.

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

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPermissionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.permissions.get_permissions()
        """
        _response = self._raw_client.get_permissions(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            page=page,
            request_options=request_options,
        )
        return _response.data

    def create_permission(
        self,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        comment: typing.Optional[CreatePermissionRequestComment] = OMIT,
        create: typing.Optional[CreatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[CreatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[CreatePermissionRequestExplain] = OMIT,
        read: typing.Optional[CreatePermissionRequestRead] = OMIT,
        role: typing.Optional[int] = OMIT,
        read_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        status: typing.Optional[str] = OMIT,
        status_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        update: typing.Optional[CreatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePermissionResponse:
        """
        Create a new permission.

        Parameters
        ----------
        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[str]
            What collection this permission applies to.

        comment : typing.Optional[CreatePermissionRequestComment]
            If the user can post comments.

        create : typing.Optional[CreatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[CreatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[CreatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[CreatePermissionRequestRead]
            If the user can read items.

        role : typing.Optional[int]
            Unique identifier of the role this permission applies to.

        read_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies read access for specific fields.

        status : typing.Optional[str]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[CreatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePermissionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.permissions.create_permission()
        """
        _response = self._raw_client.create_permission(
            meta=meta,
            collection=collection,
            comment=comment,
            create=create,
            delete=delete,
            explain=explain,
            read=read,
            role=role,
            read_field_blacklist=read_field_blacklist,
            status=status,
            status_blacklist=status_blacklist,
            update=update,
            write_field_blacklist=write_field_blacklist,
            request_options=request_options,
        )
        return _response.data

    def delete_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing permissions.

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
        client.permissions.delete_permissions()
        """
        _response = self._raw_client.delete_permissions(request_options=request_options)
        return _response.data

    def update_permissions(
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
        data: typing.Optional[UpdatePermissionsRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePermissionsResponse:
        """
        Update multiple permissions at the same time.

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

        data : typing.Optional[UpdatePermissionsRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePermissionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.permissions.update_permissions()
        """
        _response = self._raw_client.update_permissions(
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

    def get_my_permissions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMyPermissionsResponse:
        """
        List the permissions that apply to the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMyPermissionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.permissions.get_my_permissions()
        """
        _response = self._raw_client.get_my_permissions(request_options=request_options)
        return _response.data

    def get_permission(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPermissionResponse:
        """
        Retrieve a single permissions object by unique identifier.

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
        GetPermissionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.permissions.get_permission(
            id=1,
        )
        """
        _response = self._raw_client.get_permission(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def delete_permission(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing permission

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
        client.permissions.delete_permission(
            id=1,
        )
        """
        _response = self._raw_client.delete_permission(id, request_options=request_options)
        return _response.data

    def update_permission(
        self,
        id: int,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        comment: typing.Optional[UpdatePermissionRequestComment] = OMIT,
        create: typing.Optional[UpdatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[UpdatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[UpdatePermissionRequestExplain] = OMIT,
        read: typing.Optional[UpdatePermissionRequestRead] = OMIT,
        read_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        role: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        update: typing.Optional[UpdatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePermissionResponse:
        """
        Update an existing permission

        Parameters
        ----------
        id : int
            Index

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[typing.Dict[str, typing.Any]]
            What collection this permission applies to.

        comment : typing.Optional[UpdatePermissionRequestComment]
            If the user can post comments. `full`.

        create : typing.Optional[UpdatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[UpdatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[UpdatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[UpdatePermissionRequestRead]
            If the user can read items.

        read_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies read access for specific fields.

        role : typing.Optional[typing.Dict[str, typing.Any]]
            Unique identifier of the role this permission applies to.

        status : typing.Optional[typing.Dict[str, typing.Any]]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[UpdatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePermissionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.permissions.update_permission(
            id=1,
        )
        """
        _response = self._raw_client.update_permission(
            id,
            meta=meta,
            collection=collection,
            comment=comment,
            create=create,
            delete=delete,
            explain=explain,
            read=read,
            read_field_blacklist=read_field_blacklist,
            role=role,
            status=status,
            status_blacklist=status_blacklist,
            update=update,
            write_field_blacklist=write_field_blacklist,
            request_options=request_options,
        )
        return _response.data


class AsyncPermissionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPermissionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPermissionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPermissionsClient
        """
        return self._raw_client

    async def get_permissions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPermissionsResponse:
        """
        List all permissions.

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

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPermissionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.permissions.get_permissions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_permissions(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            page=page,
            request_options=request_options,
        )
        return _response.data

    async def create_permission(
        self,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        comment: typing.Optional[CreatePermissionRequestComment] = OMIT,
        create: typing.Optional[CreatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[CreatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[CreatePermissionRequestExplain] = OMIT,
        read: typing.Optional[CreatePermissionRequestRead] = OMIT,
        role: typing.Optional[int] = OMIT,
        read_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        status: typing.Optional[str] = OMIT,
        status_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        update: typing.Optional[CreatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreatePermissionResponse:
        """
        Create a new permission.

        Parameters
        ----------
        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[str]
            What collection this permission applies to.

        comment : typing.Optional[CreatePermissionRequestComment]
            If the user can post comments.

        create : typing.Optional[CreatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[CreatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[CreatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[CreatePermissionRequestRead]
            If the user can read items.

        role : typing.Optional[int]
            Unique identifier of the role this permission applies to.

        read_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies read access for specific fields.

        status : typing.Optional[str]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[CreatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePermissionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.permissions.create_permission()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_permission(
            meta=meta,
            collection=collection,
            comment=comment,
            create=create,
            delete=delete,
            explain=explain,
            read=read,
            role=role,
            read_field_blacklist=read_field_blacklist,
            status=status,
            status_blacklist=status_blacklist,
            update=update,
            write_field_blacklist=write_field_blacklist,
            request_options=request_options,
        )
        return _response.data

    async def delete_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing permissions.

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
            await client.permissions.delete_permissions()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_permissions(request_options=request_options)
        return _response.data

    async def update_permissions(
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
        data: typing.Optional[UpdatePermissionsRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePermissionsResponse:
        """
        Update multiple permissions at the same time.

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

        data : typing.Optional[UpdatePermissionsRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePermissionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.permissions.update_permissions()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_permissions(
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

    async def get_my_permissions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMyPermissionsResponse:
        """
        List the permissions that apply to the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMyPermissionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.permissions.get_my_permissions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_permissions(request_options=request_options)
        return _response.data

    async def get_permission(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPermissionResponse:
        """
        Retrieve a single permissions object by unique identifier.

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
        GetPermissionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.permissions.get_permission(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_permission(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    async def delete_permission(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing permission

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
            await client.permissions.delete_permission(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_permission(id, request_options=request_options)
        return _response.data

    async def update_permission(
        self,
        id: int,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        comment: typing.Optional[UpdatePermissionRequestComment] = OMIT,
        create: typing.Optional[UpdatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[UpdatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[UpdatePermissionRequestExplain] = OMIT,
        read: typing.Optional[UpdatePermissionRequestRead] = OMIT,
        read_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        role: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        update: typing.Optional[UpdatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdatePermissionResponse:
        """
        Update an existing permission

        Parameters
        ----------
        id : int
            Index

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[typing.Dict[str, typing.Any]]
            What collection this permission applies to.

        comment : typing.Optional[UpdatePermissionRequestComment]
            If the user can post comments. `full`.

        create : typing.Optional[UpdatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[UpdatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[UpdatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[UpdatePermissionRequestRead]
            If the user can read items.

        read_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies read access for specific fields.

        role : typing.Optional[typing.Dict[str, typing.Any]]
            Unique identifier of the role this permission applies to.

        status : typing.Optional[typing.Dict[str, typing.Any]]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[UpdatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdatePermissionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.permissions.update_permission(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_permission(
            id,
            meta=meta,
            collection=collection,
            comment=comment,
            create=create,
            delete=delete,
            explain=explain,
            read=read,
            read_field_blacklist=read_field_blacklist,
            role=role,
            status=status,
            status_blacklist=status_blacklist,
            update=update,
            write_field_blacklist=write_field_blacklist,
            request_options=request_options,
        )
        return _response.data
