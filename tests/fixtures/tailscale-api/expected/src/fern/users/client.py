

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user import User
from .raw_client import AsyncRawUsersClient, RawUsersClient
from .types.list_users_request_role import ListUsersRequestRole
from .types.list_users_request_type import ListUsersRequestType
from .types.list_users_response import ListUsersResponse
from .types.update_user_role_request_role import UpdateUserRoleRequestRole


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def list_users(
        self,
        tailnet: str,
        *,
        type: typing.Optional[ListUsersRequestType] = None,
        role: typing.Optional[ListUsersRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUsersResponse:
        """
        List all users of a tailnet.

        OAuth Scope: `users:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        type : typing.Optional[ListUsersRequestType]
            Allows for filtering the output by user type.

        role : typing.Optional[ListUsersRequestRole]
            Allows for filtering the output by user role. Learn more about [user roles](kb/1138/user-roles).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUsersResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.list_users(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.list_users(tailnet, type=type, role=role, request_options=request_options)
        return _response.data

    def get_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Retrieve details about the specified user.

        OAuth Scope: `users:read`.

        Parameters
        ----------
        user_id : str
            ID of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.get_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.get_user(user_id, request_options=request_options)
        return _response.data

    def update_user_role(
        self,
        user_id: str,
        *,
        role: typing.Optional[UpdateUserRoleRequestRole] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the role for the specified user.

        Learn more about [user roles](kb/1138/user-roles).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot update their own user's role.

        Parameters
        ----------
        user_id : str
            ID of the user.

        role : typing.Optional[UpdateUserRoleRequestRole]
            The role of the user. Learn more about [user roles](kb/1138/user-roles).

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
        client.users.update_user_role(
            user_id="userId",
        )
        """
        _response = self._raw_client.update_user_role(user_id, role=role, request_options=request_options)
        return _response.data

    def approve_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Approve a pending user's access to the tailnet.
        This is a no-op if user approval has not been enabled for the tailnet, or if the user is already approved.

        User approval can be managed using the [tailnet settings endpoints](#tag/tailnetsettings).

        Learn more about [user approval](/kb/1239/user-approval) and [enabling user approval for your network](/kb/1239/user-approval#enable-user-approval-for-your-network).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot approve their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
        client.users.approve_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.approve_user(user_id, request_options=request_options)
        return _response.data

    def suspend_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Suspends a user from their tailnet. Learn more about [suspending users](/kb/1145/remove-team-members#suspending-users).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot suspend their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
        client.users.suspend_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.suspend_user(user_id, request_options=request_options)
        return _response.data

    def restore_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Restores a suspended user's access to their tailnet. Learn more about [restoring users](/kb/1145/remove-team-members#restoring-users).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot restore their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
        client.users.restore_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.restore_user(user_id, request_options=request_options)
        return _response.data

    def delete_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a user from their tailnet. Learn more about [deleting users](/kb/1145/remove-team-members#deleting-users).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot delete their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
        client.users.delete_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def list_users(
        self,
        tailnet: str,
        *,
        type: typing.Optional[ListUsersRequestType] = None,
        role: typing.Optional[ListUsersRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUsersResponse:
        """
        List all users of a tailnet.

        OAuth Scope: `users:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        type : typing.Optional[ListUsersRequestType]
            Allows for filtering the output by user type.

        role : typing.Optional[ListUsersRequestRole]
            Allows for filtering the output by user role. Learn more about [user roles](kb/1138/user-roles).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUsersResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.list_users(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_users(tailnet, type=type, role=role, request_options=request_options)
        return _response.data

    async def get_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Retrieve details about the specified user.

        OAuth Scope: `users:read`.

        Parameters
        ----------
        user_id : str
            ID of the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user(user_id, request_options=request_options)
        return _response.data

    async def update_user_role(
        self,
        user_id: str,
        *,
        role: typing.Optional[UpdateUserRoleRequestRole] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the role for the specified user.

        Learn more about [user roles](kb/1138/user-roles).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot update their own user's role.

        Parameters
        ----------
        user_id : str
            ID of the user.

        role : typing.Optional[UpdateUserRoleRequestRole]
            The role of the user. Learn more about [user roles](kb/1138/user-roles).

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
            await client.users.update_user_role(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_role(user_id, role=role, request_options=request_options)
        return _response.data

    async def approve_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Approve a pending user's access to the tailnet.
        This is a no-op if user approval has not been enabled for the tailnet, or if the user is already approved.

        User approval can be managed using the [tailnet settings endpoints](#tag/tailnetsettings).

        Learn more about [user approval](/kb/1239/user-approval) and [enabling user approval for your network](/kb/1239/user-approval#enable-user-approval-for-your-network).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot approve their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
            await client.users.approve_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_user(user_id, request_options=request_options)
        return _response.data

    async def suspend_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Suspends a user from their tailnet. Learn more about [suspending users](/kb/1145/remove-team-members#suspending-users).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot suspend their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
            await client.users.suspend_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.suspend_user(user_id, request_options=request_options)
        return _response.data

    async def restore_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Restores a suspended user's access to their tailnet. Learn more about [restoring users](/kb/1145/remove-team-members#restoring-users).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot restore their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
            await client.users.restore_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_user(user_id, request_options=request_options)
        return _response.data

    async def delete_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a user from their tailnet. Learn more about [deleting users](/kb/1145/remove-team-members#deleting-users).

        OAuth Scope: `users`.

        > ⓘ User-based access tokens cannot delete their own user.

        Parameters
        ----------
        user_id : str
            ID of the user.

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
            await client.users.delete_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data
