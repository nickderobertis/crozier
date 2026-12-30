

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.permission_grant_list_response import PermissionGrantListResponse
from ..types.permission_grant_response import PermissionGrantResponse
from ..types.principal_group_list_response import PrincipalGroupListResponse
from ..types.principal_group_member_list_response import PrincipalGroupMemberListResponse
from ..types.principal_group_response import PrincipalGroupResponse
from .raw_client import AsyncRawAuthZClient, RawAuthZClient
from .types.principal_group_create_request_kind import PrincipalGroupCreateRequestKind


OMIT = typing.cast(typing.Any, ...)


class AuthZClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthZClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthZClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthZClient
        """
        return self._raw_client

    def ankole_web_auth_z_group_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupListResponse
            Principal groups

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_index()
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_auth_z_group_controller_create(
        self,
        *,
        display_name: str,
        name: str,
        computed_condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        kind: typing.Optional[PrincipalGroupCreateRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        display_name : str

        name : str
            Lowercase stable policy key

        computed_condition : typing.Optional[str]
            CEL condition required when kind is computed

        description : typing.Optional[str]

        kind : typing.Optional[PrincipalGroupCreateRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_create(
            display_name="display_name",
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_create(
            display_name=display_name,
            name=name,
            computed_condition=computed_condition,
            description=description,
            kind=kind,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_auth_z_group_controller_preview_computed_members(
        self, *, condition: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Parameters
        ----------
        condition : str
            CEL condition over the principal object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_preview_computed_members(
            condition="condition",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_preview_computed_members(
            condition=condition, request_options=request_options
        )
        return _response.data

    def ankole_web_auth_z_group_controller_add_member(
        self, name: str, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Parameters
        ----------
        name : str


        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_add_member(
            name="name",
            principal_uid="principal_uid",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_add_member(
            name, principal_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_auth_z_group_controller_remove_member(
        self, name: str, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Parameters
        ----------
        name : str


        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_remove_member(
            name="name",
            principal_uid="principal_uid",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_remove_member(
            name, principal_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_auth_z_group_controller_show(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_show(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_show(name, request_options=request_options)
        return _response.data

    def ankole_web_auth_z_group_controller_delete(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_delete(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_delete(name, request_options=request_options)
        return _response.data

    def ankole_web_auth_z_group_controller_update(
        self,
        name: str,
        *,
        computed_condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        name : str


        computed_condition : typing.Optional[str]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_update(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_update(
            name,
            computed_condition=computed_condition,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_permission_grant_controller_create(
        self,
        *,
        action: str,
        resource_pattern: str,
        condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        group_name: typing.Optional[str] = OMIT,
        principal_uid: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        action : str
            Exact action token without colons

        resource_pattern : str
            AuthZ resource glob pattern, for example workspace:**

        condition : typing.Optional[str]

        description : typing.Optional[str]

        group_name : typing.Optional[str]

        principal_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_permission_grant_controller_create(
            action="action",
            resource_pattern="resource_pattern",
        )
        """
        _response = self._raw_client.ankole_web_permission_grant_controller_create(
            action=action,
            resource_pattern=resource_pattern,
            condition=condition,
            description=description,
            group_name=group_name,
            principal_uid=principal_uid,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_auth_z_group_controller_members(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Static groups return stored memberships. Computed groups return the members evaluated from their condition.

        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_members(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_members(name, request_options=request_options)
        return _response.data

    def ankole_web_permission_grant_controller_show(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_permission_grant_controller_show(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_permission_grant_controller_show(id, request_options=request_options)
        return _response.data

    def ankole_web_permission_grant_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_permission_grant_controller_delete(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_permission_grant_controller_delete(id, request_options=request_options)
        return _response.data

    def ankole_web_permission_grant_controller_update(
        self,
        id: str,
        *,
        action: typing.Optional[str] = OMIT,
        condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        resource_pattern: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        id : str


        action : typing.Optional[str]

        condition : typing.Optional[str]

        description : typing.Optional[str]

        resource_pattern : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_permission_grant_controller_update(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_permission_grant_controller_update(
            id,
            action=action,
            condition=condition,
            description=description,
            resource_pattern=resource_pattern,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_auth_z_group_controller_grants(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantListResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantListResponse
            Permission grants

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auth_z.ankole_web_auth_z_group_controller_grants(
            name="name",
        )
        """
        _response = self._raw_client.ankole_web_auth_z_group_controller_grants(name, request_options=request_options)
        return _response.data


class AsyncAuthZClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthZClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthZClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthZClient
        """
        return self._raw_client

    async def ankole_web_auth_z_group_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupListResponse
            Principal groups

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_index(request_options=request_options)
        return _response.data

    async def ankole_web_auth_z_group_controller_create(
        self,
        *,
        display_name: str,
        name: str,
        computed_condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        kind: typing.Optional[PrincipalGroupCreateRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        display_name : str

        name : str
            Lowercase stable policy key

        computed_condition : typing.Optional[str]
            CEL condition required when kind is computed

        description : typing.Optional[str]

        kind : typing.Optional[PrincipalGroupCreateRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_create(
                display_name="display_name",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_create(
            display_name=display_name,
            name=name,
            computed_condition=computed_condition,
            description=description,
            kind=kind,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_preview_computed_members(
        self, *, condition: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Parameters
        ----------
        condition : str
            CEL condition over the principal object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_preview_computed_members(
                condition="condition",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_preview_computed_members(
            condition=condition, request_options=request_options
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_add_member(
        self, name: str, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Parameters
        ----------
        name : str


        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_add_member(
                name="name",
                principal_uid="principal_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_add_member(
            name, principal_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_remove_member(
        self, name: str, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Parameters
        ----------
        name : str


        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_remove_member(
                name="name",
                principal_uid="principal_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_remove_member(
            name, principal_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_show(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_show(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_show(
            name, request_options=request_options
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_delete(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_delete(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_delete(
            name, request_options=request_options
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_update(
        self,
        name: str,
        *,
        computed_condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrincipalGroupResponse:
        """
        Parameters
        ----------
        name : str


        computed_condition : typing.Optional[str]

        description : typing.Optional[str]

        display_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupResponse
            Principal group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_update(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_update(
            name,
            computed_condition=computed_condition,
            description=description,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_permission_grant_controller_create(
        self,
        *,
        action: str,
        resource_pattern: str,
        condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        group_name: typing.Optional[str] = OMIT,
        principal_uid: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        action : str
            Exact action token without colons

        resource_pattern : str
            AuthZ resource glob pattern, for example workspace:**

        condition : typing.Optional[str]

        description : typing.Optional[str]

        group_name : typing.Optional[str]

        principal_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_permission_grant_controller_create(
                action="action",
                resource_pattern="resource_pattern",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_permission_grant_controller_create(
            action=action,
            resource_pattern=resource_pattern,
            condition=condition,
            description=description,
            group_name=group_name,
            principal_uid=principal_uid,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_members(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PrincipalGroupMemberListResponse:
        """
        Static groups return stored memberships. Computed groups return the members evaluated from their condition.

        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrincipalGroupMemberListResponse
            Principal group members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_members(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_members(
            name, request_options=request_options
        )
        return _response.data

    async def ankole_web_permission_grant_controller_show(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_permission_grant_controller_show(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_permission_grant_controller_show(
            id, request_options=request_options
        )
        return _response.data

    async def ankole_web_permission_grant_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_permission_grant_controller_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_permission_grant_controller_delete(
            id, request_options=request_options
        )
        return _response.data

    async def ankole_web_permission_grant_controller_update(
        self,
        id: str,
        *,
        action: typing.Optional[str] = OMIT,
        condition: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        resource_pattern: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PermissionGrantResponse:
        """
        Parameters
        ----------
        id : str


        action : typing.Optional[str]

        condition : typing.Optional[str]

        description : typing.Optional[str]

        resource_pattern : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantResponse
            Permission grant

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_permission_grant_controller_update(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_permission_grant_controller_update(
            id,
            action=action,
            condition=condition,
            description=description,
            resource_pattern=resource_pattern,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_auth_z_group_controller_grants(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PermissionGrantListResponse:
        """
        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PermissionGrantListResponse
            Permission grants

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auth_z.ankole_web_auth_z_group_controller_grants(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_auth_z_group_controller_grants(
            name, request_options=request_options
        )
        return _response.data
