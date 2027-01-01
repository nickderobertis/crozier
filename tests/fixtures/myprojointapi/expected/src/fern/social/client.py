

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user import User
from .raw_client import AsyncRawSocialClient, RawSocialClient


OMIT = typing.cast(typing.Any, ...)


class SocialClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSocialClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSocialClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSocialClient
        """
        return self._raw_client

    def _25e8bc697c69bc82832bdfba86a92fed(
        self, *, search: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        search : str
            Search string to be matched against username, email, name, and lastname

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            Users found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.social._25e8bc697c69bc82832bdfba86a92fed(
            search="search",
        )
        """
        _response = self._raw_client._25e8bc697c69bc82832bdfba86a92fed(search=search, request_options=request_options)
        return _response.data

    def _0438be8f9290e351c4674a2fe6e61815(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.social._0438be8f9290e351c4674a2fe6e61815(
            user_id=1,
        )
        """
        _response = self._raw_client._0438be8f9290e351c4674a2fe6e61815(user_id, request_options=request_options)
        return _response.data

    def _7dc180e2a517bdbebf25ec33511d8946(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of subscribers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.social._7dc180e2a517bdbebf25ec33511d8946(
            user_id=1,
        )
        """
        _response = self._raw_client._7dc180e2a517bdbebf25ec33511d8946(user_id, request_options=request_options)
        return _response.data

    def _63ebedad8facb37e0efc8a0b5db9e40f(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of subscriptions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.social._63ebedad8facb37e0efc8a0b5db9e40f(
            user_id=1,
        )
        """
        _response = self._raw_client._63ebedad8facb37e0efc8a0b5db9e40f(user_id, request_options=request_options)
        return _response.data

    def d011fb09a1bcb5b33734d942c4705266(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of friends (mutual followers)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.social.d011fb09a1bcb5b33734d942c4705266(
            user_id=1,
        )
        """
        _response = self._raw_client.d011fb09a1bcb5b33734d942c4705266(user_id, request_options=request_options)
        return _response.data

    def a1b4a7e45b31ade2336251960b82f340(
        self, *, user_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : typing.Optional[int]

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
        client.social.a1b4a7e45b31ade2336251960b82f340()
        """
        _response = self._raw_client.a1b4a7e45b31ade2336251960b82f340(user_id=user_id, request_options=request_options)
        return _response.data

    def _6e9a25349ddaa1f47b8abd8a84a7bb7f(
        self, *, user_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : typing.Optional[int]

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
        client.social._6e9a25349ddaa1f47b8abd8a84a7bb7f()
        """
        _response = self._raw_client._6e9a25349ddaa1f47b8abd8a84a7bb7f(user_id=user_id, request_options=request_options)
        return _response.data


class AsyncSocialClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSocialClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSocialClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSocialClient
        """
        return self._raw_client

    async def _25e8bc697c69bc82832bdfba86a92fed(
        self, *, search: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        search : str
            Search string to be matched against username, email, name, and lastname

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            Users found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.social._25e8bc697c69bc82832bdfba86a92fed(
                search="search",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._25e8bc697c69bc82832bdfba86a92fed(
            search=search, request_options=request_options
        )
        return _response.data

    async def _0438be8f9290e351c4674a2fe6e61815(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> User:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.social._0438be8f9290e351c4674a2fe6e61815(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._0438be8f9290e351c4674a2fe6e61815(user_id, request_options=request_options)
        return _response.data

    async def _7dc180e2a517bdbebf25ec33511d8946(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of subscribers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.social._7dc180e2a517bdbebf25ec33511d8946(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._7dc180e2a517bdbebf25ec33511d8946(user_id, request_options=request_options)
        return _response.data

    async def _63ebedad8facb37e0efc8a0b5db9e40f(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of subscriptions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.social._63ebedad8facb37e0efc8a0b5db9e40f(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._63ebedad8facb37e0efc8a0b5db9e40f(user_id, request_options=request_options)
        return _response.data

    async def d011fb09a1bcb5b33734d942c4705266(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[User]:
        """
        Parameters
        ----------
        user_id : int
            ID of the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[User]
            List of friends (mutual followers)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.social.d011fb09a1bcb5b33734d942c4705266(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.d011fb09a1bcb5b33734d942c4705266(user_id, request_options=request_options)
        return _response.data

    async def a1b4a7e45b31ade2336251960b82f340(
        self, *, user_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : typing.Optional[int]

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
            await client.social.a1b4a7e45b31ade2336251960b82f340()


        asyncio.run(main())
        """
        _response = await self._raw_client.a1b4a7e45b31ade2336251960b82f340(
            user_id=user_id, request_options=request_options
        )
        return _response.data

    async def _6e9a25349ddaa1f47b8abd8a84a7bb7f(
        self, *, user_id: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : typing.Optional[int]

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
            await client.social._6e9a25349ddaa1f47b8abd8a84a7bb7f()


        asyncio.run(main())
        """
        _response = await self._raw_client._6e9a25349ddaa1f47b8abd8a84a7bb7f(
            user_id=user_id, request_options=request_options
        )
        return _response.data
