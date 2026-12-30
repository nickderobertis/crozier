

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.app_access import AppAccess
from ..types.app_invites import AppInvites
from .raw_client import AsyncRawAppsClient, RawAppsClient
from .types.invite_to_app_request_role import InviteToAppRequestRole


OMIT = typing.cast(typing.Any, ...)


class AppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppsClient
        """
        return self._raw_client

    def get_app_access(self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AppAccess:
        """
        The people the caller invited to the app, oldest first. An invite no one has accepted yet shows its address alone, in state `pending`; once a person signs in at the app with the invited address it is `active`, and names their account. `organization` is set on an organization's app, whose members always open it. `password` says when the app's password was set, and is null when it has none: a private app with a password also opens for anyone who types it, with no Latere account. `actions` are what the caller may do here: `set_password` is among them where the installation offers app passwords. Where it is absent no password can be set, and one that is set opens nothing until it is offered again; `password` still says it is there, and it can still be removed. `limits` are the bounds of the list and of a password. The list is answered only to those who may change the app's settings: its owner, or an organization's owners and admins. Who may open the app is its general access, set on the app itself: these people are let in when it is private, and anyone with its address when it is public or unlisted.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppAccess
            The people with access.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.apps.get_app_access(
            app_id="app_id",
        )
        """
        _response = self._raw_client.get_app_access(app_id, request_options=request_options)
        return _response.data

    def invite_to_app(
        self,
        app_id: str,
        *,
        emails: typing.Sequence[str],
        role: typing.Optional[InviteToAppRequestRole] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AppInvites:
        """
        Adds addresses to the app's list as viewers, who open the app at its address when it is private, and nothing else of it. A person is let in when they sign in at the app with the invited address, and from then on by their account, whatever address it holds later. Nothing is mailed: the caller sends the app's address to the people they invited. At most 20 addresses a call. The caller's own address and an address already on the list are skipped and listed in `skipped`; when every address is skipped the answer is 200. An app has at most 50 people with access, pending invites included, and a person makes at most 100 invites in 24 hours across their apps.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        emails : typing.Sequence[str]

        role : typing.Optional[InviteToAppRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppInvites
            Every address was skipped; nothing was added.

        Examples
        --------
        from fern.apps import InviteToAppRequestRole

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.apps.invite_to_app(
            app_id="app_id",
            emails=["pilot@harbor.example"],
            role=InviteToAppRequestRole.VIEWER,
        )
        """
        _response = self._raw_client.invite_to_app(app_id, emails=emails, role=role, request_options=request_options)
        return _response.data

    def set_app_password(
        self, app_id: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Sets the app's password, or replaces the one it has. While the app is private, anyone who opens its address and types the password opens the app and its previews, with no Latere account and no sign-in; its owner, an organization's members and the people invited still sign in. A password is `limits.min_password` to `limits.max_password` characters of the access read, 8 to 128, each Unicode code point counted and nothing trimmed, so spaces count. It is kept as a slow hash and is in no answer afterwards: the caller is the only one who holds it. Replacing a password ends every visit made with the old one within a minute. A password on an app that is public or unlisted opens nothing more, since anyone with the address opens such an app already. A private app that is made unlisted or public loses its password, however the change is made, and the visits made with it end within a minute. Offered where the access read's `actions` name `set_password`.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        password : str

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
        client.apps.set_app_password(
            app_id="app_id",
            password="harbor-wall-at-low-tide",
        )
        """
        _response = self._raw_client.set_app_password(app_id, password=password, request_options=request_options)
        return _response.data

    def remove_app_password(self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes the app's password at once: the app then opens only for its owner, an organization's members and the people invited, each signed in, and every visit made with the password ends within a minute. Removing a password that is not set is no error. A password is removed whether or not the installation still offers setting one.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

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
        client.apps.remove_app_password(
            app_id="app_id",
        )
        """
        _response = self._raw_client.remove_app_password(app_id, request_options=request_options)
        return _response.data

    def revoke_app_access(
        self, app_id: str, access_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Removes the row at once: a pending invite stops matching, and a person already in is refused at their next visit, within a minute. Removing a row that is not there is no error.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        access_id : str
            A row's id, `inv_` and 26 characters, as the list answers it.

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
        client.apps.revoke_app_access(
            app_id="app_id",
            access_id="access_id",
        )
        """
        _response = self._raw_client.revoke_app_access(app_id, access_id, request_options=request_options)
        return _response.data


class AsyncAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppsClient
        """
        return self._raw_client

    async def get_app_access(
        self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AppAccess:
        """
        The people the caller invited to the app, oldest first. An invite no one has accepted yet shows its address alone, in state `pending`; once a person signs in at the app with the invited address it is `active`, and names their account. `organization` is set on an organization's app, whose members always open it. `password` says when the app's password was set, and is null when it has none: a private app with a password also opens for anyone who types it, with no Latere account. `actions` are what the caller may do here: `set_password` is among them where the installation offers app passwords. Where it is absent no password can be set, and one that is set opens nothing until it is offered again; `password` still says it is there, and it can still be removed. `limits` are the bounds of the list and of a password. The list is answered only to those who may change the app's settings: its owner, or an organization's owners and admins. Who may open the app is its general access, set on the app itself: these people are let in when it is private, and anyone with its address when it is public or unlisted.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppAccess
            The people with access.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.apps.get_app_access(
                app_id="app_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_app_access(app_id, request_options=request_options)
        return _response.data

    async def invite_to_app(
        self,
        app_id: str,
        *,
        emails: typing.Sequence[str],
        role: typing.Optional[InviteToAppRequestRole] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AppInvites:
        """
        Adds addresses to the app's list as viewers, who open the app at its address when it is private, and nothing else of it. A person is let in when they sign in at the app with the invited address, and from then on by their account, whatever address it holds later. Nothing is mailed: the caller sends the app's address to the people they invited. At most 20 addresses a call. The caller's own address and an address already on the list are skipped and listed in `skipped`; when every address is skipped the answer is 200. An app has at most 50 people with access, pending invites included, and a person makes at most 100 invites in 24 hours across their apps.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        emails : typing.Sequence[str]

        role : typing.Optional[InviteToAppRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppInvites
            Every address was skipped; nothing was added.

        Examples
        --------
        import asyncio

        from fern.apps import InviteToAppRequestRole

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.apps.invite_to_app(
                app_id="app_id",
                emails=["pilot@harbor.example"],
                role=InviteToAppRequestRole.VIEWER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invite_to_app(
            app_id, emails=emails, role=role, request_options=request_options
        )
        return _response.data

    async def set_app_password(
        self, app_id: str, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Sets the app's password, or replaces the one it has. While the app is private, anyone who opens its address and types the password opens the app and its previews, with no Latere account and no sign-in; its owner, an organization's members and the people invited still sign in. A password is `limits.min_password` to `limits.max_password` characters of the access read, 8 to 128, each Unicode code point counted and nothing trimmed, so spaces count. It is kept as a slow hash and is in no answer afterwards: the caller is the only one who holds it. Replacing a password ends every visit made with the old one within a minute. A password on an app that is public or unlisted opens nothing more, since anyone with the address opens such an app already. A private app that is made unlisted or public loses its password, however the change is made, and the visits made with it end within a minute. Offered where the access read's `actions` name `set_password`.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        password : str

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
            await client.apps.set_app_password(
                app_id="app_id",
                password="harbor-wall-at-low-tide",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_app_password(app_id, password=password, request_options=request_options)
        return _response.data

    async def remove_app_password(
        self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Removes the app's password at once: the app then opens only for its owner, an organization's members and the people invited, each signed in, and every visit made with the password ends within a minute. Removing a password that is not set is no error. A password is removed whether or not the installation still offers setting one.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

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
            await client.apps.remove_app_password(
                app_id="app_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_app_password(app_id, request_options=request_options)
        return _response.data

    async def revoke_app_access(
        self, app_id: str, access_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Removes the row at once: a pending invite stops matching, and a person already in is refused at their next visit, within a minute. Removing a row that is not there is no error.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        access_id : str
            A row's id, `inv_` and 26 characters, as the list answers it.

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
            await client.apps.revoke_app_access(
                app_id="app_id",
                access_id="access_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_app_access(app_id, access_id, request_options=request_options)
        return _response.data
