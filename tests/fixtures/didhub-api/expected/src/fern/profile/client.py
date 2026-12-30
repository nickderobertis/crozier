

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.profile import Profile
from ..types.system_request import SystemRequest
from .raw_client import AsyncRawProfileClient, RawProfileClient


OMIT = typing.cast(typing.Any, ...)


class ProfileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileClient
        """
        return self._raw_client

    def set_own_avatar(self, *, upload_id: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        upload_id : str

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
        client.profile.set_own_avatar(
            upload_id="uploadId",
        )
        """
        _response = self._raw_client.set_own_avatar(upload_id=upload_id, request_options=request_options)
        return _response.data

    def delete_own_avatar(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.profile.delete_own_avatar()
        """
        _response = self._raw_client.delete_own_avatar(request_options=request_options)
        return _response.data

    def me_request_system(
        self, *, note: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SystemRequest:
        """
        Parameters
        ----------
        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemRequest
            System request created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.profile.me_request_system()
        """
        _response = self._raw_client.me_request_system(note=note, request_options=request_options)
        return _response.data

    def get_own_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> Profile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Profile

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.profile.get_own_profile()
        """
        _response = self._raw_client.get_own_profile(request_options=request_options)
        return _response.data

    def update_own_profile(
        self,
        *,
        id: str,
        username: str,
        display_name: typing.Optional[str] = OMIT,
        about_me: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        bio: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Profile:
        """
        Parameters
        ----------
        id : str

        username : str

        display_name : typing.Optional[str]

        about_me : typing.Optional[str]

        avatar : typing.Optional[str]

        bio : typing.Optional[str]

        timezone : typing.Optional[str]

        pronouns : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Updated profile

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.profile.update_own_profile(
            id="id",
            username="username",
        )
        """
        _response = self._raw_client.update_own_profile(
            id=id,
            username=username,
            display_name=display_name,
            about_me=about_me,
            avatar=avatar,
            bio=bio,
            timezone=timezone,
            pronouns=pronouns,
            request_options=request_options,
        )
        return _response.data


class AsyncProfileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileClient
        """
        return self._raw_client

    async def set_own_avatar(self, *, upload_id: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        upload_id : str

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
            await client.profile.set_own_avatar(
                upload_id="uploadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_own_avatar(upload_id=upload_id, request_options=request_options)
        return _response.data

    async def delete_own_avatar(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.profile.delete_own_avatar()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_own_avatar(request_options=request_options)
        return _response.data

    async def me_request_system(
        self, *, note: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SystemRequest:
        """
        Parameters
        ----------
        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemRequest
            System request created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.profile.me_request_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.me_request_system(note=note, request_options=request_options)
        return _response.data

    async def get_own_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> Profile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Profile

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.profile.get_own_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_own_profile(request_options=request_options)
        return _response.data

    async def update_own_profile(
        self,
        *,
        id: str,
        username: str,
        display_name: typing.Optional[str] = OMIT,
        about_me: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        bio: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Profile:
        """
        Parameters
        ----------
        id : str

        username : str

        display_name : typing.Optional[str]

        about_me : typing.Optional[str]

        avatar : typing.Optional[str]

        bio : typing.Optional[str]

        timezone : typing.Optional[str]

        pronouns : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Updated profile

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.profile.update_own_profile(
                id="id",
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_own_profile(
            id=id,
            username=username,
            display_name=display_name,
            about_me=about_me,
            avatar=avatar,
            bio=bio,
            timezone=timezone,
            pronouns=pronouns,
            request_options=request_options,
        )
        return _response.data
