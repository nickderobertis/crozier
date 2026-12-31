

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user_response import UserResponse
from ..types.username_availability_response import UsernameAvailabilityResponse
from .raw_client import AsyncRawUsersClient, RawUsersClient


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

    def get_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Retrieves account metadata for the currently authenticated user. Requires the `user:read`
        scope when called with an API key.

        This returns identity metadata only — resume, cover letter, and portfolio content is never
        exposed here. Results are cached for 30 minutes and refreshed on write.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User information fetched successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.get_current_user()
        """
        _response = self._raw_client.get_current_user(request_options=request_options)
        return _response.data

    def update_user_name(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Updates the display name of the authenticated user. Requires the `user:write` scope when
        called with an API key.

        The email address is read-only through this API. Leading and trailing whitespace is trimmed
        before validation.

        Parameters
        ----------
        name : str
            Name cannot be null or empty when updating.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User name updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.update_user_name(
            name="VeriWorkly",
        )
        """
        _response = self._raw_client.update_user_name(name=name, request_options=request_options)
        return _response.data

    def set_username(self, *, username: str, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Claims the authenticated user's username. Requires the `user:write` scope when called with an
        API key.

        The username is the public identifier in share-link URLs (`/share/{username}/{slug}`) and, for
        accounts holding `custom_subdomain`, the published-portfolio subdomain — so a user cannot
        create a share link until one is set.

        **A username can only be set once.** Once the account has one, this endpoint rejects any
        different value with `409 Username is locked and cannot be changed`. Re-sending the value the
        account already holds is a no-op and returns `200`, so the call is safe to retry.

        The submitted value is **normalised before validation**: lowercased, non-`[a-z0-9_-]`
        characters folded to hyphens, leading/trailing hyphens stripped, and truncated to 32
        characters. `Jane.Doe` and `jane-doe` therefore claim the same username. It must survive
        normalisation as 3–32 characters and must not be a reserved word (`admin`, `api`, `app`,
        `docs`, and similar platform-owned names). Check with
        `GET /users/{username}/availability` before committing.

        A successful claim invalidates the caller's cached session so the new username is visible
        immediately rather than at the end of the session-cache TTL.

        Parameters
        ----------
        username : str
            Normalised server-side before the validity check runs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Username updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.set_username(
            username="veriworkly-user",
        )
        """
        _response = self._raw_client.set_username(username=username, request_options=request_options)
        return _response.data

    def update_auto_sync(
        self, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> UserResponse:
        """
        Turns the account-level background document sync on or off. Requires the `user:write` scope
        when called with an API key.

        This is the account-wide switch. It does not override a document's own `keepLocalOnly` flag —
        a document opted out individually stays local even with auto-sync on. Turning auto-sync off
        does not delete anything already synced; it only stops new local edits from being pushed.

        Defaults to `true` on a new account. A successful change invalidates the caller's cached
        session.

        Parameters
        ----------
        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Auto sync preference updated successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.update_auto_sync(
            enabled=True,
        )
        """
        _response = self._raw_client.update_auto_sync(enabled=enabled, request_options=request_options)
        return _response.data

    def check_username_availability(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UsernameAvailabilityResponse:
        """
        Reports whether a username can be claimed. Intended to drive live feedback in a username
        picker before `PUT /users/me/username` is called.

        This route carries **no API-key scope gate**, unlike the rest of the Users module — but it is
        still not anonymous, so it needs an API key or a whitelisted first-party origin.

        The path segment is normalised the same way the update endpoint normalises it, and
        `normalizedUsername` echoes back the value that would actually be stored. A `200` with
        `available: false` is the normal negative answer — an unavailable name is not an error.

        Parameters
        ----------
        username : str
            The candidate username. Normalised server-side before the lookup.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsernameAvailabilityResponse
            Username availability fetched successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.users.check_username_availability(
            username="username",
        )
        """
        _response = self._raw_client.check_username_availability(username, request_options=request_options)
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

    async def get_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Retrieves account metadata for the currently authenticated user. Requires the `user:read`
        scope when called with an API key.

        This returns identity metadata only — resume, cover letter, and portfolio content is never
        exposed here. Results are cached for 30 minutes and refreshed on write.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User information fetched successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.get_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_user(request_options=request_options)
        return _response.data

    async def update_user_name(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserResponse:
        """
        Updates the display name of the authenticated user. Requires the `user:write` scope when
        called with an API key.

        The email address is read-only through this API. Leading and trailing whitespace is trimmed
        before validation.

        Parameters
        ----------
        name : str
            Name cannot be null or empty when updating.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User name updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.update_user_name(
                name="VeriWorkly",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_name(name=name, request_options=request_options)
        return _response.data

    async def set_username(
        self, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserResponse:
        """
        Claims the authenticated user's username. Requires the `user:write` scope when called with an
        API key.

        The username is the public identifier in share-link URLs (`/share/{username}/{slug}`) and, for
        accounts holding `custom_subdomain`, the published-portfolio subdomain — so a user cannot
        create a share link until one is set.

        **A username can only be set once.** Once the account has one, this endpoint rejects any
        different value with `409 Username is locked and cannot be changed`. Re-sending the value the
        account already holds is a no-op and returns `200`, so the call is safe to retry.

        The submitted value is **normalised before validation**: lowercased, non-`[a-z0-9_-]`
        characters folded to hyphens, leading/trailing hyphens stripped, and truncated to 32
        characters. `Jane.Doe` and `jane-doe` therefore claim the same username. It must survive
        normalisation as 3–32 characters and must not be a reserved word (`admin`, `api`, `app`,
        `docs`, and similar platform-owned names). Check with
        `GET /users/{username}/availability` before committing.

        A successful claim invalidates the caller's cached session so the new username is visible
        immediately rather than at the end of the session-cache TTL.

        Parameters
        ----------
        username : str
            Normalised server-side before the validity check runs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Username updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.set_username(
                username="veriworkly-user",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_username(username=username, request_options=request_options)
        return _response.data

    async def update_auto_sync(
        self, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> UserResponse:
        """
        Turns the account-level background document sync on or off. Requires the `user:write` scope
        when called with an API key.

        This is the account-wide switch. It does not override a document's own `keepLocalOnly` flag —
        a document opted out individually stays local even with auto-sync on. Turning auto-sync off
        does not delete anything already synced; it only stops new local edits from being pushed.

        Defaults to `true` on a new account. A successful change invalidates the caller's cached
        session.

        Parameters
        ----------
        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Auto sync preference updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.update_auto_sync(
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_auto_sync(enabled=enabled, request_options=request_options)
        return _response.data

    async def check_username_availability(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UsernameAvailabilityResponse:
        """
        Reports whether a username can be claimed. Intended to drive live feedback in a username
        picker before `PUT /users/me/username` is called.

        This route carries **no API-key scope gate**, unlike the rest of the Users module — but it is
        still not anonymous, so it needs an API key or a whitelisted first-party origin.

        The path segment is normalised the same way the update endpoint normalises it, and
        `normalizedUsername` echoes back the value that would actually be stored. A `200` with
        `available: false` is the normal negative answer — an unavailable name is not an error.

        Parameters
        ----------
        username : str
            The candidate username. Normalised server-side before the lookup.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsernameAvailabilityResponse
            Username availability fetched successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.users.check_username_availability(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_username_availability(username, request_options=request_options)
        return _response.data
