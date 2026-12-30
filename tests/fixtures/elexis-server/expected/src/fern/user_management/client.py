

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user import User
from .raw_client import AsyncRawUserManagementClient, RawUserManagementClient


OMIT = typing.cast(typing.Any, ...)


class UserManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserManagementClient
        """
        return self._raw_client

    def get_users(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[User]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Lists all users in the system.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.get_users()
        """
        _response = self._raw_client.get_users(request_options=request_options)
        return _response.data

    def create_user(
        self,
        *,
        id: str,
        email: str,
        first_name: typing.Optional[str] = OMIT,
        family_name: typing.Optional[str] = OMIT,
        associated_contact_id: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Creates a new user and, if no assocatiedContactId is provided, an associated contact in the database

        Parameters
        ----------
        id : str
            The unique identifier / username of the user.

        email : str
            The email of the user.

        first_name : typing.Optional[str]
            The first name of the user.

        family_name : typing.Optional[str]
            The family name of the user.

        associated_contact_id : typing.Optional[str]
            The id of the associated contact, if used during create `firstName`, `familyName` and `email` are ignored.

        roles : typing.Optional[typing.Sequence[str]]
            The access roles assigned to the user.

        groups : typing.Optional[typing.Sequence[str]]
            The groups this user belongs to.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.create_user(
            id="id",
            email="email",
        )
        """
        _response = self._raw_client.create_user(
            id=id,
            email=email,
            first_name=first_name,
            family_name=family_name,
            associated_contact_id=associated_contact_id,
            roles=roles,
            groups=groups,
            request_options=request_options,
        )
        return _response.data

    def list_available_groups(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>The user groups a user may be a member of.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.list_available_groups()
        """
        _response = self._raw_client.list_available_groups(request_options=request_options)
        return _response.data

    def list_available_roles(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>The access roles assignable to a user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.list_available_roles()
        """
        _response = self._raw_client.list_available_roles(request_options=request_options)
        return _response.data

    def upstream_sync_to_keycloak(
        self, *, username: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Synchronizes the user to the Keycloak server. Creates the user if it does not exist. Updates the user if it exists.

        Parameters
        ----------
        username : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful sync, returns keycloak user data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.upstream_sync_to_keycloak()
        """
        _response = self._raw_client.upstream_sync_to_keycloak(username=username, request_options=request_options)
        return _response.data

    def get_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.get_user(
            id="id",
        )
        """
        _response = self._raw_client.get_user(id, request_options=request_options)
        return _response.data

    def update_user(
        self,
        id_: str,
        *,
        id: str,
        email: str,
        first_name: typing.Optional[str] = OMIT,
        family_name: typing.Optional[str] = OMIT,
        associated_contact_id: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Requires the associatedContactId to be set. Updates the user and the associated contact.

        Parameters
        ----------
        id_ : str

        id : str
            The unique identifier / username of the user.

        email : str
            The email of the user.

        first_name : typing.Optional[str]
            The first name of the user.

        family_name : typing.Optional[str]
            The family name of the user.

        associated_contact_id : typing.Optional[str]
            The id of the associated contact, if used during create `firstName`, `familyName` and `email` are ignored.

        roles : typing.Optional[typing.Sequence[str]]
            The access roles assigned to the user.

        groups : typing.Optional[typing.Sequence[str]]
            The groups this user belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.update_user(
            id_="id",
            id="id",
            email="email",
        )
        """
        _response = self._raw_client.update_user(
            id_,
            id=id,
            email=email,
            first_name=first_name,
            family_name=family_name,
            associated_contact_id=associated_contact_id,
            roles=roles,
            groups=groups,
            request_options=request_options,
        )
        return _response.data

    def delete_user(
        self,
        id: str,
        *,
        cascade_keycloak: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Removes the user from the database, does not remove the associated contact

        Parameters
        ----------
        id : str

        cascade_keycloak : typing.Optional[bool]
            Cascade delete operation to keycloak

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.delete_user(
            id="id",
        )
        """
        _response = self._raw_client.delete_user(id, cascade_keycloak=cascade_keycloak, request_options=request_options)
        return _response.data

    def set_user_password(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Sets the user password

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.user_management.set_user_password(
            id="id",
        )
        """
        _response = self._raw_client.set_user_password(id, request_options=request_options)
        return _response.data


class AsyncUserManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserManagementClient
        """
        return self._raw_client

    async def get_users(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[User]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Lists all users in the system.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.get_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users(request_options=request_options)
        return _response.data

    async def create_user(
        self,
        *,
        id: str,
        email: str,
        first_name: typing.Optional[str] = OMIT,
        family_name: typing.Optional[str] = OMIT,
        associated_contact_id: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Creates a new user and, if no assocatiedContactId is provided, an associated contact in the database

        Parameters
        ----------
        id : str
            The unique identifier / username of the user.

        email : str
            The email of the user.

        first_name : typing.Optional[str]
            The first name of the user.

        family_name : typing.Optional[str]
            The family name of the user.

        associated_contact_id : typing.Optional[str]
            The id of the associated contact, if used during create `firstName`, `familyName` and `email` are ignored.

        roles : typing.Optional[typing.Sequence[str]]
            The access roles assigned to the user.

        groups : typing.Optional[typing.Sequence[str]]
            The groups this user belongs to.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.create_user(
                id="id",
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user(
            id=id,
            email=email,
            first_name=first_name,
            family_name=family_name,
            associated_contact_id=associated_contact_id,
            roles=roles,
            groups=groups,
            request_options=request_options,
        )
        return _response.data

    async def list_available_groups(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>The user groups a user may be a member of.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.list_available_groups()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_available_groups(request_options=request_options)
        return _response.data

    async def list_available_roles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>The access roles assignable to a user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.list_available_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_available_roles(request_options=request_options)
        return _response.data

    async def upstream_sync_to_keycloak(
        self, *, username: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Synchronizes the user to the Keycloak server. Creates the user if it does not exist. Updates the user if it exists.

        Parameters
        ----------
        username : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful sync, returns keycloak user data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.upstream_sync_to_keycloak()


        asyncio.run(main())
        """
        _response = await self._raw_client.upstream_sync_to_keycloak(username=username, request_options=request_options)
        return _response.data

    async def get_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.get_user(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user(id, request_options=request_options)
        return _response.data

    async def update_user(
        self,
        id_: str,
        *,
        id: str,
        email: str,
        first_name: typing.Optional[str] = OMIT,
        family_name: typing.Optional[str] = OMIT,
        associated_contact_id: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        groups: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Requires the associatedContactId to be set. Updates the user and the associated contact.

        Parameters
        ----------
        id_ : str

        id : str
            The unique identifier / username of the user.

        email : str
            The email of the user.

        first_name : typing.Optional[str]
            The first name of the user.

        family_name : typing.Optional[str]
            The family name of the user.

        associated_contact_id : typing.Optional[str]
            The id of the associated contact, if used during create `firstName`, `familyName` and `email` are ignored.

        roles : typing.Optional[typing.Sequence[str]]
            The access roles assigned to the user.

        groups : typing.Optional[typing.Sequence[str]]
            The groups this user belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.update_user(
                id_="id",
                id="id",
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(
            id_,
            id=id,
            email=email,
            first_name=first_name,
            family_name=family_name,
            associated_contact_id=associated_contact_id,
            roles=roles,
            groups=groups,
            request_options=request_options,
        )
        return _response.data

    async def delete_user(
        self,
        id: str,
        *,
        cascade_keycloak: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Removes the user from the database, does not remove the associated contact

        Parameters
        ----------
        id : str

        cascade_keycloak : typing.Optional[bool]
            Cascade delete operation to keycloak

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.delete_user(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(
            id, cascade_keycloak=cascade_keycloak, request_options=request_options
        )
        return _response.data

    async def set_user_password(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>Sets the user password

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user_management.set_user_password(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_user_password(id, request_options=request_options)
        return _response.data
