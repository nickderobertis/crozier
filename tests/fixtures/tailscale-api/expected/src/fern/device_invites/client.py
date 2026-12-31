

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device_invite import DeviceInvite
from .raw_client import AsyncRawDeviceInvitesClient, RawDeviceInvitesClient
from .types.accept_device_invite_response import AcceptDeviceInviteResponse
from .types.create_device_invites_request_body_item import CreateDeviceInvitesRequestBodyItem


OMIT = typing.cast(typing.Any, ...)


class DeviceInvitesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeviceInvitesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeviceInvitesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeviceInvitesClient
        """
        return self._raw_client

    def list_device_invites(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DeviceInvite]:
        """
        List all share invites for a device.

        OAuth Scope: `device_invites:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DeviceInvite]
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_invites.list_device_invites(
            device_id="deviceId",
        )
        """
        _response = self._raw_client.list_device_invites(device_id, request_options=request_options)
        return _response.data

    def create_device_invites(
        self,
        device_id: str,
        *,
        request: typing.Sequence[CreateDeviceInvitesRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DeviceInvite]:
        """
        Create new share invites for a device.

        Note that device invites cannot be created using an API access token generated from an OAuth client as the shared device is scoped to a user.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request : typing.Sequence[CreateDeviceInvitesRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DeviceInvite]
            Successful operation.

        Examples
        --------
        from fern.device_invites import CreateDeviceInvitesRequestBodyItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_invites.create_device_invites(
            device_id="deviceId",
            request=[CreateDeviceInvitesRequestBodyItem()],
        )
        """
        _response = self._raw_client.create_device_invites(device_id, request=request, request_options=request_options)
        return _response.data

    def get_device_invite(
        self, device_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceInvite:
        """
        Retrieve a specific device invite.

        OAuth Scope: `device_invites:read`.

        Parameters
        ----------
        device_invite_id : str
            ID of the device invite.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceInvite
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_invites.get_device_invite(
            device_invite_id="deviceInviteId",
        )
        """
        _response = self._raw_client.get_device_invite(device_invite_id, request_options=request_options)
        return _response.data

    def delete_device_invite(
        self, device_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific device invite.

        OAuth Scope: `device_invites`.

        Parameters
        ----------
        device_invite_id : str
            ID of the device invite.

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
        client.device_invites.delete_device_invite(
            device_invite_id="deviceInviteId",
        )
        """
        _response = self._raw_client.delete_device_invite(device_invite_id, request_options=request_options)
        return _response.data

    def resend_device_invite(
        self, device_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Resend a device invite by email. You can only use this if the specified invite
        was originally created with an email specified.
        Refer to [creating device invites for a device](#tag/deviceinvites/post/device/{deviceId}/device-invites).

        Note: Invite resends are rate limited to one per minute.

        Note that device invites cannot be resent using an API access token generated from an OAuth client as the shared device is scoped to a user.

        Parameters
        ----------
        device_invite_id : str
            ID of the device invite.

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
        client.device_invites.resend_device_invite(
            device_invite_id="deviceInviteId",
        )
        """
        _response = self._raw_client.resend_device_invite(device_invite_id, request_options=request_options)
        return _response.data

    def accept_device_invite(
        self, *, invite: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AcceptDeviceInviteResponse:
        """
        Accepts the invitation to share a device into the requesting user's tailnet.

        Note that device invites cannot be accepted using an API access token generated from an OAuth client as the shared device is scoped to a user.

        Parameters
        ----------
        invite : str
            The URL of the invite (in the form `https://login.tailscale.com/admin/invite/{code}`) or the `{code}` component of the URL.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AcceptDeviceInviteResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_invites.accept_device_invite(
            invite="https://login.tailscale.com/admin/invite/xxxxxx",
        )
        """
        _response = self._raw_client.accept_device_invite(invite=invite, request_options=request_options)
        return _response.data


class AsyncDeviceInvitesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeviceInvitesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeviceInvitesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeviceInvitesClient
        """
        return self._raw_client

    async def list_device_invites(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DeviceInvite]:
        """
        List all share invites for a device.

        OAuth Scope: `device_invites:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DeviceInvite]
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_invites.list_device_invites(
                device_id="deviceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_device_invites(device_id, request_options=request_options)
        return _response.data

    async def create_device_invites(
        self,
        device_id: str,
        *,
        request: typing.Sequence[CreateDeviceInvitesRequestBodyItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DeviceInvite]:
        """
        Create new share invites for a device.

        Note that device invites cannot be created using an API access token generated from an OAuth client as the shared device is scoped to a user.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request : typing.Sequence[CreateDeviceInvitesRequestBodyItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DeviceInvite]
            Successful operation.

        Examples
        --------
        import asyncio

        from fern.device_invites import CreateDeviceInvitesRequestBodyItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_invites.create_device_invites(
                device_id="deviceId",
                request=[CreateDeviceInvitesRequestBodyItem()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_device_invites(
            device_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_device_invite(
        self, device_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceInvite:
        """
        Retrieve a specific device invite.

        OAuth Scope: `device_invites:read`.

        Parameters
        ----------
        device_invite_id : str
            ID of the device invite.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceInvite
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_invites.get_device_invite(
                device_invite_id="deviceInviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_invite(device_invite_id, request_options=request_options)
        return _response.data

    async def delete_device_invite(
        self, device_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific device invite.

        OAuth Scope: `device_invites`.

        Parameters
        ----------
        device_invite_id : str
            ID of the device invite.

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
            await client.device_invites.delete_device_invite(
                device_invite_id="deviceInviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_device_invite(device_invite_id, request_options=request_options)
        return _response.data

    async def resend_device_invite(
        self, device_invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Resend a device invite by email. You can only use this if the specified invite
        was originally created with an email specified.
        Refer to [creating device invites for a device](#tag/deviceinvites/post/device/{deviceId}/device-invites).

        Note: Invite resends are rate limited to one per minute.

        Note that device invites cannot be resent using an API access token generated from an OAuth client as the shared device is scoped to a user.

        Parameters
        ----------
        device_invite_id : str
            ID of the device invite.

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
            await client.device_invites.resend_device_invite(
                device_invite_id="deviceInviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_device_invite(device_invite_id, request_options=request_options)
        return _response.data

    async def accept_device_invite(
        self, *, invite: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AcceptDeviceInviteResponse:
        """
        Accepts the invitation to share a device into the requesting user's tailnet.

        Note that device invites cannot be accepted using an API access token generated from an OAuth client as the shared device is scoped to a user.

        Parameters
        ----------
        invite : str
            The URL of the invite (in the form `https://login.tailscale.com/admin/invite/{code}`) or the `{code}` component of the URL.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AcceptDeviceInviteResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_invites.accept_device_invite(
                invite="https://login.tailscale.com/admin/invite/xxxxxx",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_device_invite(invite=invite, request_options=request_options)
        return _response.data
