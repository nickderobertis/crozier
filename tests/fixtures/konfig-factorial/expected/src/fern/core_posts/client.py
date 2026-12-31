

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.post import Post
from .raw_client import AsyncRawCorePostsClient, RawCorePostsClient


OMIT = typing.cast(typing.Any, ...)


class CorePostsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCorePostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCorePostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCorePostsClient
        """
        return self._raw_client

    def get_posts(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Post]:
        """
        This endpoint allows you to fetch a collection of posts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Post]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_posts.get_posts()
        """
        _response = self._raw_client.get_posts(request_options=request_options)
        return _response.data

    def create_a_post(
        self,
        id_path_param: str,
        *,
        id: int,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        stars_at: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        send_notifications: typing.Optional[bool] = OMIT,
        delete_cover_image: typing.Optional[bool] = OMIT,
        image: typing.Optional[bytes] = OMIT,
        allow_comments_and_reactions: typing.Optional[bool] = OMIT,
        attachments: typing.Optional[bytes] = OMIT,
        deleted_attachments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Post]:
        """
        Create a Post

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : int

        title : typing.Optional[str]

        description : typing.Optional[str]

        stars_at : typing.Optional[str]

        location : typing.Optional[str]

        send_notifications : typing.Optional[bool]

        delete_cover_image : typing.Optional[bool]

        image : typing.Optional[bytes]

        allow_comments_and_reactions : typing.Optional[bool]

        attachments : typing.Optional[bytes]

        deleted_attachments : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Post]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_posts.create_a_post(
            id_path_param="id",
            id=1,
        )
        """
        _response = self._raw_client.create_a_post(
            id_path_param,
            id=id,
            title=title,
            description=description,
            stars_at=stars_at,
            location=location,
            send_notifications=send_notifications,
            delete_cover_image=delete_cover_image,
            image=image,
            allow_comments_and_reactions=allow_comments_and_reactions,
            attachments=attachments,
            deleted_attachments=deleted_attachments,
            request_options=request_options,
        )
        return _response.data

    def get_post(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Post:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Post
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_posts.get_post(
            id="id",
        )
        """
        _response = self._raw_client.get_post(id, request_options=request_options)
        return _response.data

    def delete_post(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Post:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Post
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_posts.delete_post(
            id="id",
        )
        """
        _response = self._raw_client.delete_post(id, request_options=request_options)
        return _response.data


class AsyncCorePostsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCorePostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCorePostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCorePostsClient
        """
        return self._raw_client

    async def get_posts(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Post]:
        """
        This endpoint allows you to fetch a collection of posts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Post]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_posts.get_posts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_posts(request_options=request_options)
        return _response.data

    async def create_a_post(
        self,
        id_path_param: str,
        *,
        id: int,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        stars_at: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        send_notifications: typing.Optional[bool] = OMIT,
        delete_cover_image: typing.Optional[bool] = OMIT,
        image: typing.Optional[bytes] = OMIT,
        allow_comments_and_reactions: typing.Optional[bool] = OMIT,
        attachments: typing.Optional[bytes] = OMIT,
        deleted_attachments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Post]:
        """
        Create a Post

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : int

        title : typing.Optional[str]

        description : typing.Optional[str]

        stars_at : typing.Optional[str]

        location : typing.Optional[str]

        send_notifications : typing.Optional[bool]

        delete_cover_image : typing.Optional[bool]

        image : typing.Optional[bytes]

        allow_comments_and_reactions : typing.Optional[bool]

        attachments : typing.Optional[bytes]

        deleted_attachments : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Post]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_posts.create_a_post(
                id_path_param="id",
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_post(
            id_path_param,
            id=id,
            title=title,
            description=description,
            stars_at=stars_at,
            location=location,
            send_notifications=send_notifications,
            delete_cover_image=delete_cover_image,
            image=image,
            allow_comments_and_reactions=allow_comments_and_reactions,
            attachments=attachments,
            deleted_attachments=deleted_attachments,
            request_options=request_options,
        )
        return _response.data

    async def get_post(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Post:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Post
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_posts.get_post(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_post(id, request_options=request_options)
        return _response.data

    async def delete_post(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Post:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Post
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_posts.delete_post(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_post(id, request_options=request_options)
        return _response.data
