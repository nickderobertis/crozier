

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.abac import Abac
from ..types.client_role_mapping import ClientRoleMapping
from ..types.deleted_entity import DeletedEntity
from ..types.role import Role
from ..types.role_mapping import RoleMapping
from ..types.where_filter import WhereFilter
from .raw_client import AsyncRawRoleControllerClient, RawRoleControllerClient
from .types.roles_fetch_response import RolesFetchResponse


OMIT = typing.cast(typing.Any, ...)


class RoleControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRoleControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRoleControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRoleControllerClient
        """
        return self._raw_client

    def roles_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RolesFetchResponse:
        """
        Fetches roles in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RolesFetchResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_controller.roles_fetch()
        """
        _response = self._raw_client.roles_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    def roles_create(
        self,
        *,
        name: str,
        abac: typing.Sequence[Abac],
        description: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        mappings: typing.Optional[typing.Sequence[RoleMapping]] = OMIT,
        client_mappings: typing.Optional[typing.Sequence[ClientRoleMapping]] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Parameters
        ----------
        name : str

        abac : typing.Sequence[Abac]

        description : typing.Optional[str]

        organization_id : typing.Optional[str]

        mappings : typing.Optional[typing.Sequence[RoleMapping]]

        client_mappings : typing.Optional[typing.Sequence[ClientRoleMapping]]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            Success

        Examples
        --------
        from fern import Abac, AccessScope, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_controller.roles_create(
            name="name",
            abac=[
                Abac(
                    access_scopes=[
                        AccessScope(
                            subject=["subject"],
                            action=["action"],
                        )
                    ],
                )
            ],
        )
        """
        _response = self._raw_client.roles_create(
            name=name,
            abac=abac,
            description=description,
            organization_id=organization_id,
            mappings=mappings,
            client_mappings=client_mappings,
            data=data,
            request_options=request_options,
        )
        return _response.data

    def roles_get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Role:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_controller.roles_get(
            id="id",
        )
        """
        _response = self._raw_client.roles_get(id, request_options=request_options)
        return _response.data

    def roles_delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DeletedEntity:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedEntity
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_controller.roles_delete(
            id="id",
        )
        """
        _response = self._raw_client.roles_delete(id, request_options=request_options)
        return _response.data

    def roles_update(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        mappings: typing.Optional[typing.Sequence[RoleMapping]] = OMIT,
        client_mappings: typing.Optional[typing.Sequence[ClientRoleMapping]] = OMIT,
        abac: typing.Optional[typing.Sequence[Abac]] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        organization_id : typing.Optional[str]

        mappings : typing.Optional[typing.Sequence[RoleMapping]]

        client_mappings : typing.Optional[typing.Sequence[ClientRoleMapping]]

        abac : typing.Optional[typing.Sequence[Abac]]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.role_controller.roles_update(
            id_path_param="id",
        )
        """
        _response = self._raw_client.roles_update(
            id_path_param,
            id=id,
            name=name,
            description=description,
            organization_id=organization_id,
            mappings=mappings,
            client_mappings=client_mappings,
            abac=abac,
            data=data,
            request_options=request_options,
        )
        return _response.data


class AsyncRoleControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRoleControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRoleControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRoleControllerClient
        """
        return self._raw_client

    async def roles_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RolesFetchResponse:
        """
        Fetches roles in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RolesFetchResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_controller.roles_fetch()


        asyncio.run(main())
        """
        _response = await self._raw_client.roles_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    async def roles_create(
        self,
        *,
        name: str,
        abac: typing.Sequence[Abac],
        description: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        mappings: typing.Optional[typing.Sequence[RoleMapping]] = OMIT,
        client_mappings: typing.Optional[typing.Sequence[ClientRoleMapping]] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Parameters
        ----------
        name : str

        abac : typing.Sequence[Abac]

        description : typing.Optional[str]

        organization_id : typing.Optional[str]

        mappings : typing.Optional[typing.Sequence[RoleMapping]]

        client_mappings : typing.Optional[typing.Sequence[ClientRoleMapping]]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            Success

        Examples
        --------
        import asyncio

        from fern import Abac, AccessScope, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_controller.roles_create(
                name="name",
                abac=[
                    Abac(
                        access_scopes=[
                            AccessScope(
                                subject=["subject"],
                                action=["action"],
                            )
                        ],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.roles_create(
            name=name,
            abac=abac,
            description=description,
            organization_id=organization_id,
            mappings=mappings,
            client_mappings=client_mappings,
            data=data,
            request_options=request_options,
        )
        return _response.data

    async def roles_get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Role:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_controller.roles_get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.roles_get(id, request_options=request_options)
        return _response.data

    async def roles_delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DeletedEntity:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedEntity
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_controller.roles_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.roles_delete(id, request_options=request_options)
        return _response.data

    async def roles_update(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        organization_id: typing.Optional[str] = OMIT,
        mappings: typing.Optional[typing.Sequence[RoleMapping]] = OMIT,
        client_mappings: typing.Optional[typing.Sequence[ClientRoleMapping]] = OMIT,
        abac: typing.Optional[typing.Sequence[Abac]] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        organization_id : typing.Optional[str]

        mappings : typing.Optional[typing.Sequence[RoleMapping]]

        client_mappings : typing.Optional[typing.Sequence[ClientRoleMapping]]

        abac : typing.Optional[typing.Sequence[Abac]]

        data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.role_controller.roles_update(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.roles_update(
            id_path_param,
            id=id,
            name=name,
            description=description,
            organization_id=organization_id,
            mappings=mappings,
            client_mappings=client_mappings,
            abac=abac,
            data=data,
            request_options=request_options,
        )
        return _response.data
