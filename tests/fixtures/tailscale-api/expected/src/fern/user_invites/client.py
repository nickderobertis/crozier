

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user_invite import UserInvite
from .raw_client import AsyncRawUserInvitesClient, RawUserInvitesClient
from .types.create_user_invites_request_body_item import CreateUserInvitesRequestBodyItem


OMIT = typing.cast(typing.Any, ...)


class UserInvitesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserInvitesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserInvitesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserInvitesClient
        """
        return self._raw_client

    def list_user_invites(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserInvite]:
        """
        List all open (not yet accepted) user invites to the tailnet.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserInvite]
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_invites.list_user_invites(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.list_user_invites(tailnet, request_options=request_options)
        return _response.data

    def create_user_invites(
        self,
        tailnet: str,
        *,
        request: typing.Sequence[CreateUserInvitesRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserInvite]:
        """
        Create, and optionally email out, new user invites to join the tailnet.

        > ⓘ Only permitted for user-owned keys, because invites require an inviting user.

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

        request : typing.Sequence[CreateUserInvitesRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserInvite]
            Successful operation.

        Examples
        --------
        from fern.user_invites import CreateUserInvitesRequestBodyItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_invites.create_user_invites(
            tailnet="example.com",
            request=[CreateUserInvitesRequestBodyItem()],
        )
        """
        _response = self._raw_client.create_user_invites(tailnet, request=request, request_options=request_options)
        return _response.data

    def get_user_invite(
        self, user_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserInvite:
        """
        Retrieve a specific user invite.

        Parameters
        ----------
        user_invite_id : str
            ID of the user invite.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserInvite
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user_invites.get_user_invite(
            user_invite_id="userInviteId",
        )
        """
        _response = self._raw_client.get_user_invite(user_invite_id, request_options=request_options)
        return _response.data

    def delete_user_invite(
        self, user_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a specific user invite.

        > ⓘ Only permitted for user-owned keys, because invites require an inviting user.

        Parameters
        ----------
        user_invite_id : str
            ID of the user invite.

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
        client.user_invites.delete_user_invite(
            user_invite_id="userInviteId",
        )
        """
        _response = self._raw_client.delete_user_invite(user_invite_id, request_options=request_options)
        return _response.data

    def resend_user_invite(
        self, user_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Resend a user invite by email. You can only use this if the specified invite
        was originally created with an email specified.
        Refer to [creating user invites for a tailnet](#tag/userinvites/post/tailnet/{tailnet}/user-invites).

        Note: Invite resends are rate limited to one per minute.

        > ⓘ Only permitted for user-owned keys, because invites require an inviting user.

        Parameters
        ----------
        user_invite_id : str
            ID of the user invite.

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
        client.user_invites.resend_user_invite(
            user_invite_id="userInviteId",
        )
        """
        _response = self._raw_client.resend_user_invite(user_invite_id, request_options=request_options)
        return _response.data


class AsyncUserInvitesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserInvitesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserInvitesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserInvitesClient
        """
        return self._raw_client

    async def list_user_invites(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserInvite]:
        """
        List all open (not yet accepted) user invites to the tailnet.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserInvite]
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_invites.list_user_invites(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_user_invites(tailnet, request_options=request_options)
        return _response.data

    async def create_user_invites(
        self,
        tailnet: str,
        *,
        request: typing.Sequence[CreateUserInvitesRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserInvite]:
        """
        Create, and optionally email out, new user invites to join the tailnet.

        > ⓘ Only permitted for user-owned keys, because invites require an inviting user.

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

        request : typing.Sequence[CreateUserInvitesRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserInvite]
            Successful operation.

        Examples
        --------
        import asyncio

        from fern.user_invites import CreateUserInvitesRequestBodyItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_invites.create_user_invites(
                tailnet="example.com",
                request=[CreateUserInvitesRequestBodyItem()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user_invites(
            tailnet, request=request, request_options=request_options
        )
        return _response.data

    async def get_user_invite(
        self, user_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserInvite:
        """
        Retrieve a specific user invite.

        Parameters
        ----------
        user_invite_id : str
            ID of the user invite.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserInvite
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user_invites.get_user_invite(
                user_invite_id="userInviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_invite(user_invite_id, request_options=request_options)
        return _response.data

    async def delete_user_invite(
        self, user_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a specific user invite.

        > ⓘ Only permitted for user-owned keys, because invites require an inviting user.

        Parameters
        ----------
        user_invite_id : str
            ID of the user invite.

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
            await client.user_invites.delete_user_invite(
                user_invite_id="userInviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_invite(user_invite_id, request_options=request_options)
        return _response.data

    async def resend_user_invite(
        self, user_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Resend a user invite by email. You can only use this if the specified invite
        was originally created with an email specified.
        Refer to [creating user invites for a tailnet](#tag/userinvites/post/tailnet/{tailnet}/user-invites).

        Note: Invite resends are rate limited to one per minute.

        > ⓘ Only permitted for user-owned keys, because invites require an inviting user.

        Parameters
        ----------
        user_invite_id : str
            ID of the user invite.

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
            await client.user_invites.resend_user_invite(
                user_invite_id="userInviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_user_invite(user_invite_id, request_options=request_options)
        return _response.data
