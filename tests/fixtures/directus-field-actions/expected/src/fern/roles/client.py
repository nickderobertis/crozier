

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRolesClient, RawRolesClient
from .types.create_role_response import CreateRoleResponse
from .types.get_role_response import GetRoleResponse
from .types.get_roles_response import GetRolesResponse
from .types.update_role_response import UpdateRoleResponse
from .types.update_roles_request_data import UpdateRolesRequestData
from .types.update_roles_response import UpdateRolesResponse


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

    def get_roles(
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
    ) -> GetRolesResponse:
        """
        List the roles.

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
        GetRolesResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roles.get_roles()
        """
        _response = self._raw_client.get_roles(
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

    def create_role(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        enforce_tfa: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        ip_access: typing.Optional[typing.Sequence[str]] = OMIT,
        module_listing: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateRoleResponse:
        """
        Create a new role.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        description : typing.Optional[str]
            Description of the role.

        enforce_tfa : typing.Optional[bool]
            Whether or not this role enforces the use of 2FA.

        external_id : typing.Optional[str]
            ID used with external services in SCIM.

        ip_access : typing.Optional[typing.Sequence[str]]
            Array of IP addresses that are allowed to connect to the API as a user of this role.

        module_listing : typing.Optional[str]
            Custom override for the admin app module bar navigation.

        name : typing.Optional[str]
            Name of the role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateRoleResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roles.create_role()
        """
        _response = self._raw_client.create_role(
            fields=fields,
            meta=meta,
            description=description,
            enforce_tfa=enforce_tfa,
            external_id=external_id,
            ip_access=ip_access,
            module_listing=module_listing,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def delete_roles(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing roles.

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
        client.roles.delete_roles()
        """
        _response = self._raw_client.delete_roles(request_options=request_options)
        return _response.data

    def update_roles(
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
        data: typing.Optional[UpdateRolesRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateRolesResponse:
        """
        Update multiple roles at the same time.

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

        data : typing.Optional[UpdateRolesRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRolesResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roles.update_roles()
        """
        _response = self._raw_client.update_roles(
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

    def get_role(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRoleResponse:
        """
        Retrieve a single role by unique identifier.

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
        GetRoleResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roles.get_role(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.get_role(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def delete_role(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing role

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
        client.roles.delete_role(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.delete_role(id, request_options=request_options)
        return _response.data

    def update_role(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        enforce_tfa: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        ip_access: typing.Optional[typing.Sequence[str]] = OMIT,
        module_listing: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateRoleResponse:
        """
        Update an existing role

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        description : typing.Optional[str]
            Description of the role.

        enforce_tfa : typing.Optional[bool]
            Whether or not this role enforces the use of 2FA.

        external_id : typing.Optional[str]
            ID used with external services in SCIM.

        ip_access : typing.Optional[typing.Sequence[str]]
            Array of IP addresses that are allowed to connect to the API as a user of this role.

        module_listing : typing.Optional[str]
            Custom override for the admin app module bar navigation.

        name : typing.Optional[str]
            Name of the role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRoleResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roles.update_role(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.update_role(
            id,
            fields=fields,
            meta=meta,
            description=description,
            enforce_tfa=enforce_tfa,
            external_id=external_id,
            ip_access=ip_access,
            module_listing=module_listing,
            name=name,
            request_options=request_options,
        )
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

    async def get_roles(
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
    ) -> GetRolesResponse:
        """
        List the roles.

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
        GetRolesResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roles.get_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_roles(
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

    async def create_role(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        enforce_tfa: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        ip_access: typing.Optional[typing.Sequence[str]] = OMIT,
        module_listing: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateRoleResponse:
        """
        Create a new role.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        description : typing.Optional[str]
            Description of the role.

        enforce_tfa : typing.Optional[bool]
            Whether or not this role enforces the use of 2FA.

        external_id : typing.Optional[str]
            ID used with external services in SCIM.

        ip_access : typing.Optional[typing.Sequence[str]]
            Array of IP addresses that are allowed to connect to the API as a user of this role.

        module_listing : typing.Optional[str]
            Custom override for the admin app module bar navigation.

        name : typing.Optional[str]
            Name of the role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateRoleResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roles.create_role()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_role(
            fields=fields,
            meta=meta,
            description=description,
            enforce_tfa=enforce_tfa,
            external_id=external_id,
            ip_access=ip_access,
            module_listing=module_listing,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def delete_roles(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing roles.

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
            await client.roles.delete_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_roles(request_options=request_options)
        return _response.data

    async def update_roles(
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
        data: typing.Optional[UpdateRolesRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateRolesResponse:
        """
        Update multiple roles at the same time.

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

        data : typing.Optional[UpdateRolesRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRolesResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roles.update_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_roles(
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

    async def get_role(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRoleResponse:
        """
        Retrieve a single role by unique identifier.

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
        GetRoleResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roles.get_role(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_role(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    async def delete_role(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing role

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
            await client.roles.delete_role(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_role(id, request_options=request_options)
        return _response.data

    async def update_role(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        enforce_tfa: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        ip_access: typing.Optional[typing.Sequence[str]] = OMIT,
        module_listing: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateRoleResponse:
        """
        Update an existing role

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        description : typing.Optional[str]
            Description of the role.

        enforce_tfa : typing.Optional[bool]
            Whether or not this role enforces the use of 2FA.

        external_id : typing.Optional[str]
            ID used with external services in SCIM.

        ip_access : typing.Optional[typing.Sequence[str]]
            Array of IP addresses that are allowed to connect to the API as a user of this role.

        module_listing : typing.Optional[str]
            Custom override for the admin app module bar navigation.

        name : typing.Optional[str]
            Name of the role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRoleResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roles.update_role(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_role(
            id,
            fields=fields,
            meta=meta,
            description=description,
            enforce_tfa=enforce_tfa,
            external_id=external_id,
            ip_access=ip_access,
            module_listing=module_listing,
            name=name,
            request_options=request_options,
        )
        return _response.data
