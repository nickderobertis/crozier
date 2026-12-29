

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bookmarks import Bookmarks
from ..types.network import Network
from ..types.pins import Pins
from ..types.preferences import Preferences
from .raw_client import AsyncRawPreferencesClient, RawPreferencesClient
from .types.preferences_patch_data import PreferencesPatchData
from .types.preferences_patch_instructions import PreferencesPatchInstructions
from .types.preferences_patch_network import PreferencesPatchNetwork
from .types.preferences_patch_profile import PreferencesPatchProfile
from .types.preferences_patch_sharing import PreferencesPatchSharing


OMIT = typing.cast(typing.Any, ...)


class PreferencesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPreferencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPreferencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPreferencesClient
        """
        return self._raw_client

    def read_preferences(self, *, request_options: typing.Optional[RequestOptions] = None) -> Preferences:
        """
        What the caller set for themselves, and which sites a session's machine may reach in the context the token names. `network` is the context's: the person's own in their personal context, the organization's in an organization's, which its owners and admins set and every member reads (`editable` is false for a member). `modes` lists only the settings the context's plan allows, narrowest first; an organization is never offered `open`. `package_managers` are the registries the two wider settings reach. `profile` and `instructions` are the person's own in every context, and are given to the sessions they start in their personal context. `sharing` is the context's too: whether a person may make a read-only link to a conversation they started, which a person's context always allows and an organization's owners and admins turn on. `pins` are the sessions, apps and projects the person pinned in the token's context, each in the order they pinned them, and `bookmarks` the turns they marked in each session there; a pin or a bookmark of something deleted, or that the person no longer reads, is dropped as they are read. A deployment that keeps no record of sessions answers no `pins` and no `bookmarks`. A member not set reads as an empty string.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Preferences
            The preferences.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preferences.read_preferences()
        """
        _response = self._raw_client.read_preferences(request_options=request_options)
        return _response.data

    def update_preferences(
        self,
        *,
        data: typing.Optional[PreferencesPatchData] = OMIT,
        instructions: typing.Optional[PreferencesPatchInstructions] = OMIT,
        network: typing.Optional[PreferencesPatchNetwork] = OMIT,
        profile: typing.Optional[PreferencesPatchProfile] = OMIT,
        sharing: typing.Optional[PreferencesPatchSharing] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Preferences:
        """
        A JSON merge patch (RFC 7396) of the members a caller sets: `network.mode`, `sharing.mode`, `profile.call_me`, `profile.work`, `instructions.text` and `data.zero_retention`. `null` returns a member to its default, and a section set to `null` returns each of those members in it. Every value is checked before anything is written, so a patch is applied whole or refused whole, and the answer is the whole document as a read answers it. Sites, pins and bookmarks are not set here: a patch replaces an array whole, so two writers would drop each other's; add and remove them one at a time. The body is `application/merge-patch+json`; `application/json` is read the same way.

        Parameters
        ----------
        data : typing.Optional[PreferencesPatchData]

        instructions : typing.Optional[PreferencesPatchInstructions]

        network : typing.Optional[PreferencesPatchNetwork]

        profile : typing.Optional[PreferencesPatchProfile]

        sharing : typing.Optional[PreferencesPatchSharing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Preferences
            The preferences after the change.

        Examples
        --------
        from fern.preferences import (
            PreferencesPatchNetwork,
            PreferencesPatchNetworkMode,
            PreferencesPatchProfile,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preferences.update_preferences(
            network=PreferencesPatchNetwork(
                mode=PreferencesPatchNetworkMode.LISTED,
            ),
            profile=PreferencesPatchProfile(
                call_me="Mara",
            ),
        )
        """
        _response = self._raw_client.update_preferences(
            data=data,
            instructions=instructions,
            network=network,
            profile=profile,
            sharing=sharing,
            request_options=request_options,
        )
        return _response.data

    def bookmark_turn(
        self, session_id: str, seq: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Bookmarks:
        """
        Marks the turn at `seq` of a session in the token's context, so a client shows it in the session's outline on every device. Marking a turn already marked changes nothing, so two clients mark without reading the bookmarks first. Only a session the caller reads in the token's context is marked. A session holds at most 50 bookmarks, and a context bookmarks turns in at most 100 sessions.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

        seq : int
            The sequence of a turn's first event in the session's log, a positive integer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bookmarks
            The turn was already marked. The answer is the bookmarks section.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preferences.bookmark_turn(
            session_id="session_id",
            seq=1,
        )
        """
        _response = self._raw_client.bookmark_turn(session_id, seq, request_options=request_options)
        return _response.data

    def unbookmark_turn(
        self, session_id: str, seq: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Removes the bookmark of the turn at `seq` of a session in the token's context. Removing one that is not there is no error.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

        seq : int
            The sequence of a turn's first event in the session's log, a positive integer.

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
        client.preferences.unbookmark_turn(
            session_id="session_id",
            seq=1,
        )
        """
        _response = self._raw_client.unbookmark_turn(session_id, seq, request_options=request_options)
        return _response.data

    def add_site(self, domain: str, *, request_options: typing.Optional[RequestOptions] = None) -> Network:
        """
        Adds a site to the context's list, which every session in the context reaches. Adding a site already there changes nothing, so a confirmation's Always allow and the settings may each add one without reading the list first. The context holds at most 200 sites. In an organization's context only its owners and admins add one.

        Parameters
        ----------
        domain : str
            A site: an exact host name such as `example.com`, or one with a single leading `*.`, such as `*.example.com`, which covers every name under it and not the name itself. Letters are read lower-cased and one trailing dot is dropped. At most 253 bytes; no address, port, scheme, path or single label.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Network
            The site was already there. The answer is the network section.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preferences.add_site(
            domain="domain",
        )
        """
        _response = self._raw_client.add_site(domain, request_options=request_options)
        return _response.data

    def remove_site(self, domain: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes a site from the context's list. Removing a site that is not there is no error. In an organization's context only its owners and admins remove one.

        Parameters
        ----------
        domain : str
            A site: an exact host name such as `example.com`, or one with a single leading `*.`, such as `*.example.com`, which covers every name under it and not the name itself. Letters are read lower-cased and one trailing dot is dropped. At most 253 bytes; no address, port, scheme, path or single label.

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
        client.preferences.remove_site(
            domain="domain",
        )
        """
        _response = self._raw_client.remove_site(domain, request_options=request_options)
        return _response.data

    def pin_app(self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Pins:
        """
        Pins an app in the token's context, after the ones pinned before it. Only an app of the token's context that the caller can open is pinned: the person's own in their personal context, the organization's in an organization's. Pinning an app already pinned changes nothing. A context holds at most 20 pinned apps.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Pins
            The app was already pinned. The answer is the pins section.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preferences.pin_app(
            app_id="app_id",
        )
        """
        _response = self._raw_client.pin_app(app_id, request_options=request_options)
        return _response.data

    def unpin_app(self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Unpins an app in the token's context. Unpinning an app that is not pinned is no error.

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
        client.preferences.unpin_app(
            app_id="app_id",
        )
        """
        _response = self._raw_client.unpin_app(app_id, request_options=request_options)
        return _response.data

    def pin_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Pins:
        """
        Pins a project in the token's context, after the ones pinned before it. Only a project the caller reads in the token's context is pinned. Pinning a project already pinned changes nothing. A context holds at most 20 pinned projects.

        Parameters
        ----------
        project_id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Pins
            The project was already pinned. The answer is the pins section.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preferences.pin_project(
            project_id="project_id",
        )
        """
        _response = self._raw_client.pin_project(project_id, request_options=request_options)
        return _response.data

    def unpin_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Unpins a project in the token's context. Unpinning a project that is not pinned is no error.

        Parameters
        ----------
        project_id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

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
        client.preferences.unpin_project(
            project_id="project_id",
        )
        """
        _response = self._raw_client.unpin_project(project_id, request_options=request_options)
        return _response.data

    def pin_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Pins:
        """
        Pins a session in the token's context, after the ones pinned before it, so a client lists it at the top. Pinning a session already pinned changes nothing, so two clients pin without reading the pins first. Only a session the caller reads in the token's context is pinned. A context holds at most 20 pins.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Pins
            The session was already pinned. The answer is the pins section.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.preferences.pin_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.pin_session(session_id, request_options=request_options)
        return _response.data

    def unpin_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Unpins a session in the token's context. Unpinning a session that is not pinned is no error.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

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
        client.preferences.unpin_session(
            session_id="session_id",
        )
        """
        _response = self._raw_client.unpin_session(session_id, request_options=request_options)
        return _response.data


class AsyncPreferencesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPreferencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPreferencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPreferencesClient
        """
        return self._raw_client

    async def read_preferences(self, *, request_options: typing.Optional[RequestOptions] = None) -> Preferences:
        """
        What the caller set for themselves, and which sites a session's machine may reach in the context the token names. `network` is the context's: the person's own in their personal context, the organization's in an organization's, which its owners and admins set and every member reads (`editable` is false for a member). `modes` lists only the settings the context's plan allows, narrowest first; an organization is never offered `open`. `package_managers` are the registries the two wider settings reach. `profile` and `instructions` are the person's own in every context, and are given to the sessions they start in their personal context. `sharing` is the context's too: whether a person may make a read-only link to a conversation they started, which a person's context always allows and an organization's owners and admins turn on. `pins` are the sessions, apps and projects the person pinned in the token's context, each in the order they pinned them, and `bookmarks` the turns they marked in each session there; a pin or a bookmark of something deleted, or that the person no longer reads, is dropped as they are read. A deployment that keeps no record of sessions answers no `pins` and no `bookmarks`. A member not set reads as an empty string.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Preferences
            The preferences.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preferences.read_preferences()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_preferences(request_options=request_options)
        return _response.data

    async def update_preferences(
        self,
        *,
        data: typing.Optional[PreferencesPatchData] = OMIT,
        instructions: typing.Optional[PreferencesPatchInstructions] = OMIT,
        network: typing.Optional[PreferencesPatchNetwork] = OMIT,
        profile: typing.Optional[PreferencesPatchProfile] = OMIT,
        sharing: typing.Optional[PreferencesPatchSharing] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Preferences:
        """
        A JSON merge patch (RFC 7396) of the members a caller sets: `network.mode`, `sharing.mode`, `profile.call_me`, `profile.work`, `instructions.text` and `data.zero_retention`. `null` returns a member to its default, and a section set to `null` returns each of those members in it. Every value is checked before anything is written, so a patch is applied whole or refused whole, and the answer is the whole document as a read answers it. Sites, pins and bookmarks are not set here: a patch replaces an array whole, so two writers would drop each other's; add and remove them one at a time. The body is `application/merge-patch+json`; `application/json` is read the same way.

        Parameters
        ----------
        data : typing.Optional[PreferencesPatchData]

        instructions : typing.Optional[PreferencesPatchInstructions]

        network : typing.Optional[PreferencesPatchNetwork]

        profile : typing.Optional[PreferencesPatchProfile]

        sharing : typing.Optional[PreferencesPatchSharing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Preferences
            The preferences after the change.

        Examples
        --------
        import asyncio

        from fern.preferences import (
            PreferencesPatchNetwork,
            PreferencesPatchNetworkMode,
            PreferencesPatchProfile,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preferences.update_preferences(
                network=PreferencesPatchNetwork(
                    mode=PreferencesPatchNetworkMode.LISTED,
                ),
                profile=PreferencesPatchProfile(
                    call_me="Mara",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_preferences(
            data=data,
            instructions=instructions,
            network=network,
            profile=profile,
            sharing=sharing,
            request_options=request_options,
        )
        return _response.data

    async def bookmark_turn(
        self, session_id: str, seq: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Bookmarks:
        """
        Marks the turn at `seq` of a session in the token's context, so a client shows it in the session's outline on every device. Marking a turn already marked changes nothing, so two clients mark without reading the bookmarks first. Only a session the caller reads in the token's context is marked. A session holds at most 50 bookmarks, and a context bookmarks turns in at most 100 sessions.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

        seq : int
            The sequence of a turn's first event in the session's log, a positive integer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bookmarks
            The turn was already marked. The answer is the bookmarks section.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preferences.bookmark_turn(
                session_id="session_id",
                seq=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bookmark_turn(session_id, seq, request_options=request_options)
        return _response.data

    async def unbookmark_turn(
        self, session_id: str, seq: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Removes the bookmark of the turn at `seq` of a session in the token's context. Removing one that is not there is no error.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

        seq : int
            The sequence of a turn's first event in the session's log, a positive integer.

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
            await client.preferences.unbookmark_turn(
                session_id="session_id",
                seq=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unbookmark_turn(session_id, seq, request_options=request_options)
        return _response.data

    async def add_site(self, domain: str, *, request_options: typing.Optional[RequestOptions] = None) -> Network:
        """
        Adds a site to the context's list, which every session in the context reaches. Adding a site already there changes nothing, so a confirmation's Always allow and the settings may each add one without reading the list first. The context holds at most 200 sites. In an organization's context only its owners and admins add one.

        Parameters
        ----------
        domain : str
            A site: an exact host name such as `example.com`, or one with a single leading `*.`, such as `*.example.com`, which covers every name under it and not the name itself. Letters are read lower-cased and one trailing dot is dropped. At most 253 bytes; no address, port, scheme, path or single label.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Network
            The site was already there. The answer is the network section.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preferences.add_site(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_site(domain, request_options=request_options)
        return _response.data

    async def remove_site(self, domain: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes a site from the context's list. Removing a site that is not there is no error. In an organization's context only its owners and admins remove one.

        Parameters
        ----------
        domain : str
            A site: an exact host name such as `example.com`, or one with a single leading `*.`, such as `*.example.com`, which covers every name under it and not the name itself. Letters are read lower-cased and one trailing dot is dropped. At most 253 bytes; no address, port, scheme, path or single label.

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
            await client.preferences.remove_site(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_site(domain, request_options=request_options)
        return _response.data

    async def pin_app(self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Pins:
        """
        Pins an app in the token's context, after the ones pinned before it. Only an app of the token's context that the caller can open is pinned: the person's own in their personal context, the organization's in an organization's. Pinning an app already pinned changes nothing. A context holds at most 20 pinned apps.

        Parameters
        ----------
        app_id : str
            An app's id, as the Apps API answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Pins
            The app was already pinned. The answer is the pins section.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preferences.pin_app(
                app_id="app_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pin_app(app_id, request_options=request_options)
        return _response.data

    async def unpin_app(self, app_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Unpins an app in the token's context. Unpinning an app that is not pinned is no error.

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
            await client.preferences.unpin_app(
                app_id="app_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unpin_app(app_id, request_options=request_options)
        return _response.data

    async def pin_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Pins:
        """
        Pins a project in the token's context, after the ones pinned before it. Only a project the caller reads in the token's context is pinned. Pinning a project already pinned changes nothing. A context holds at most 20 pinned projects.

        Parameters
        ----------
        project_id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Pins
            The project was already pinned. The answer is the pins section.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preferences.pin_project(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pin_project(project_id, request_options=request_options)
        return _response.data

    async def unpin_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Unpins a project in the token's context. Unpinning a project that is not pinned is no error.

        Parameters
        ----------
        project_id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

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
            await client.preferences.unpin_project(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unpin_project(project_id, request_options=request_options)
        return _response.data

    async def pin_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Pins:
        """
        Pins a session in the token's context, after the ones pinned before it, so a client lists it at the top. Pinning a session already pinned changes nothing, so two clients pin without reading the pins first. Only a session the caller reads in the token's context is pinned. A context holds at most 20 pins.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Pins
            The session was already pinned. The answer is the pins section.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.preferences.pin_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pin_session(session_id, request_options=request_options)
        return _response.data

    async def unpin_session(self, session_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Unpins a session in the token's context. Unpinning a session that is not pinned is no error.

        Parameters
        ----------
        session_id : str
            A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.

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
            await client.preferences.unpin_session(
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unpin_session(session_id, request_options=request_options)
        return _response.data
