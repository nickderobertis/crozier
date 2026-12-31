

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.rbac_rule import RbacRule
from ..types.role_list_response import RoleListResponse
from ..types.role_response import RoleResponse
from .raw_client import AsyncRawRolesClient, RawRolesClient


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

    def list_roles(self, *, request_options: typing.Optional[RequestOptions] = None) -> RoleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.list_roles()
        """
        _response = self._raw_client.list_roles(request_options=request_options)
        return _response.data

    def create_role(
        self,
        *,
        name: str,
        rules: typing.Sequence[RbacRule],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleResponse:
        """
        Parameters
        ----------
        name : str

        rules : typing.Sequence[RbacRule]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Created

        Examples
        --------
        from fern import FernApi, RbacRule

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.create_role(
            name="name",
            rules=[
                RbacRule(
                    api_groups=["apiGroups"],
                    resources=["resources"],
                    verbs=["verbs"],
                )
            ],
        )
        """
        _response = self._raw_client.create_role(
            name=name, rules=rules, api_version=api_version, kind=kind, request_options=request_options
        )
        return _response.data

    def create_role_from_yaml(
        self, *, role: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RoleResponse:
        """
        Parameters
        ----------
        role : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.create_role_from_yaml()
        """
        _response = self._raw_client.create_role_from_yaml(role=role, request_options=request_options)
        return _response.data

    def get_role(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> RoleResponse:
        """
        Parameters
        ----------
        name : str
            Role name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.get_role(
            name="name",
        )
        """
        _response = self._raw_client.get_role(name, request_options=request_options)
        return _response.data

    def delete_role(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Role name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.delete_role(
            name="name",
        )
        """
        _response = self._raw_client.delete_role(name, request_options=request_options)
        return _response.data

    def update_role(
        self,
        name_: str,
        *,
        name: str,
        rules: typing.Sequence[RbacRule],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleResponse:
        """
        Parameters
        ----------
        name_ : str
            Role name

        name : str

        rules : typing.Sequence[RbacRule]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Success

        Examples
        --------
        from fern import FernApi, RbacRule

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.update_role(
            name_="name",
            name="name",
            rules=[
                RbacRule(
                    api_groups=["apiGroups"],
                    resources=["resources"],
                    verbs=["verbs"],
                )
            ],
        )
        """
        _response = self._raw_client.update_role(
            name_, name=name, rules=rules, api_version=api_version, kind=kind, request_options=request_options
        )
        return _response.data

    def update_role_from_yaml(
        self,
        name: str,
        *,
        role: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleResponse:
        """
        Parameters
        ----------
        name : str
            Role name

        role : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.update_role_from_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_role_from_yaml(name, role=role, request_options=request_options)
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

    async def list_roles(self, *, request_options: typing.Optional[RequestOptions] = None) -> RoleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.list_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_roles(request_options=request_options)
        return _response.data

    async def create_role(
        self,
        *,
        name: str,
        rules: typing.Sequence[RbacRule],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleResponse:
        """
        Parameters
        ----------
        name : str

        rules : typing.Sequence[RbacRule]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RbacRule

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.create_role(
                name="name",
                rules=[
                    RbacRule(
                        api_groups=["apiGroups"],
                        resources=["resources"],
                        verbs=["verbs"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_role(
            name=name, rules=rules, api_version=api_version, kind=kind, request_options=request_options
        )
        return _response.data

    async def create_role_from_yaml(
        self, *, role: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RoleResponse:
        """
        Parameters
        ----------
        role : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.create_role_from_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_role_from_yaml(role=role, request_options=request_options)
        return _response.data

    async def get_role(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> RoleResponse:
        """
        Parameters
        ----------
        name : str
            Role name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.get_role(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_role(name, request_options=request_options)
        return _response.data

    async def delete_role(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Role name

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.delete_role(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_role(name, request_options=request_options)
        return _response.data

    async def update_role(
        self,
        name_: str,
        *,
        name: str,
        rules: typing.Sequence[RbacRule],
        api_version: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleResponse:
        """
        Parameters
        ----------
        name_ : str
            Role name

        name : str

        rules : typing.Sequence[RbacRule]

        api_version : typing.Optional[str]

        kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RbacRule

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.update_role(
                name_="name",
                name="name",
                rules=[
                    RbacRule(
                        api_groups=["apiGroups"],
                        resources=["resources"],
                        verbs=["verbs"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_role(
            name_, name=name, rules=rules, api_version=api_version, kind=kind, request_options=request_options
        )
        return _response.data

    async def update_role_from_yaml(
        self,
        name: str,
        *,
        role: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoleResponse:
        """
        Parameters
        ----------
        name : str
            Role name

        role : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoleResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.update_role_from_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_role_from_yaml(name, role=role, request_options=request_options)
        return _response.data
