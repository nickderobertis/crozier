

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.post_credit_scene import PostCreditScene
from .raw_client import AsyncRawPostCreditScenesClient, RawPostCreditScenesClient
from .types.get_api_v1post_credit_scenes_response import GetApiV1PostCreditScenesResponse


class PostCreditScenesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPostCreditScenesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPostCreditScenesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPostCreditScenesClient
        """
        return self._raw_client

    def get_api_v1post_credit_scenes(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1PostCreditScenesResponse:
        """
        List structured post- and mid-credits scenes across movies and TV shows

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated post-credit scene properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1PostCreditScenesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_credit_scenes.get_api_v1post_credit_scenes(
            page=1,
            limit=10,
            columns="description",
            order="movie_id,ASC",
            filter="movie_id=1",
        )
        """
        _response = self._raw_client.get_api_v1post_credit_scenes(
            page=page, limit=limit, columns=columns, order=order, filter=filter, request_options=request_options
        )
        return _response.data

    def get_api_v1post_credit_scenes_post_credit_scene_id(
        self, post_credit_scene_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostCreditScene:
        """
        Get a post-credit scene by ID

        Parameters
        ----------
        post_credit_scene_id : int
            Post-credit scene ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCreditScene
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_credit_scenes.get_api_v1post_credit_scenes_post_credit_scene_id(
            post_credit_scene_id=1,
        )
        """
        _response = self._raw_client.get_api_v1post_credit_scenes_post_credit_scene_id(
            post_credit_scene_id, request_options=request_options
        )
        return _response.data

    def get_api_v1post_credit_scenes_movie_movie_id(
        self, movie_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PostCreditScene]:
        """
        Get every post- and mid-credits scene belonging to a movie

        Parameters
        ----------
        movie_id : int
            Movie ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PostCreditScene]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_credit_scenes.get_api_v1post_credit_scenes_movie_movie_id(
            movie_id=1,
        )
        """
        _response = self._raw_client.get_api_v1post_credit_scenes_movie_movie_id(
            movie_id, request_options=request_options
        )
        return _response.data

    def get_api_v1post_credit_scenes_tvshow_tvshow_id(
        self, tvshow_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PostCreditScene]:
        """
        Get every post- and mid-credits scene belonging to a TV show

        Parameters
        ----------
        tvshow_id : int
            TV show ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PostCreditScene]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_credit_scenes.get_api_v1post_credit_scenes_tvshow_tvshow_id(
            tvshow_id=1,
        )
        """
        _response = self._raw_client.get_api_v1post_credit_scenes_tvshow_tvshow_id(
            tvshow_id, request_options=request_options
        )
        return _response.data


class AsyncPostCreditScenesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPostCreditScenesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPostCreditScenesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPostCreditScenesClient
        """
        return self._raw_client

    async def get_api_v1post_credit_scenes(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1PostCreditScenesResponse:
        """
        List structured post- and mid-credits scenes across movies and TV shows

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated post-credit scene properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1PostCreditScenesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_credit_scenes.get_api_v1post_credit_scenes(
                page=1,
                limit=10,
                columns="description",
                order="movie_id,ASC",
                filter="movie_id=1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1post_credit_scenes(
            page=page, limit=limit, columns=columns, order=order, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_api_v1post_credit_scenes_post_credit_scene_id(
        self, post_credit_scene_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostCreditScene:
        """
        Get a post-credit scene by ID

        Parameters
        ----------
        post_credit_scene_id : int
            Post-credit scene ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCreditScene
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_credit_scenes.get_api_v1post_credit_scenes_post_credit_scene_id(
                post_credit_scene_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1post_credit_scenes_post_credit_scene_id(
            post_credit_scene_id, request_options=request_options
        )
        return _response.data

    async def get_api_v1post_credit_scenes_movie_movie_id(
        self, movie_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PostCreditScene]:
        """
        Get every post- and mid-credits scene belonging to a movie

        Parameters
        ----------
        movie_id : int
            Movie ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PostCreditScene]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_credit_scenes.get_api_v1post_credit_scenes_movie_movie_id(
                movie_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1post_credit_scenes_movie_movie_id(
            movie_id, request_options=request_options
        )
        return _response.data

    async def get_api_v1post_credit_scenes_tvshow_tvshow_id(
        self, tvshow_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PostCreditScene]:
        """
        Get every post- and mid-credits scene belonging to a TV show

        Parameters
        ----------
        tvshow_id : int
            TV show ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PostCreditScene]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_credit_scenes.get_api_v1post_credit_scenes_tvshow_tvshow_id(
                tvshow_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1post_credit_scenes_tvshow_tvshow_id(
            tvshow_id, request_options=request_options
        )
        return _response.data
