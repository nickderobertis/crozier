

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.actions_cache_usage import ActionsCacheUsage
from .raw_client import AsyncRawCacheClient, RawCacheClient
from .types.list_actions_caches_request_direction import ListActionsCachesRequestDirection
from .types.list_actions_caches_request_sort import ListActionsCachesRequestSort
from .types.list_actions_caches_response import ListActionsCachesResponse


class CacheClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCacheClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCacheClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCacheClient
        """
        return self._raw_client

    def list_actions_caches(
        self,
        owner: str,
        repo: str,
        *,
        ref: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        sort: typing.Optional[ListActionsCachesRequestSort] = None,
        direction: typing.Optional[ListActionsCachesRequestDirection] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListActionsCachesResponse:
        """
        Lists the GitHub Actions caches for a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        ref : typing.Optional[str]

        key : typing.Optional[str]

        sort : typing.Optional[ListActionsCachesRequestSort]

        direction : typing.Optional[ListActionsCachesRequestDirection]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListActionsCachesResponse
            Successfully retrieved caches

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.cache.list_actions_caches(
            owner="owner",
            repo="repo",
            ref="example_value",
            key="example_value",
        )
        """
        _response = self._raw_client.list_actions_caches(
            owner,
            repo,
            ref=ref,
            key=key,
            sort=sort,
            direction=direction,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data

    def delete_actions_cache_by_key(
        self,
        owner: str,
        repo: str,
        *,
        key: str,
        ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes one or more GitHub Actions caches for a repository, using a complete cache key.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        key : str

        ref : typing.Optional[str]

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
        client.cache.delete_actions_cache_by_key(
            owner="owner",
            repo="repo",
            key="example_value",
            ref="example_value",
        )
        """
        _response = self._raw_client.delete_actions_cache_by_key(
            owner, repo, key=key, ref=ref, request_options=request_options
        )
        return _response.data

    def delete_actions_cache_by_id(
        self, owner: str, repo: str, cache_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a GitHub Actions cache for a repository, using a cache ID.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        cache_id : int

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
        client.cache.delete_actions_cache_by_id(
            owner="owner",
            repo="repo",
            cache_id=1,
        )
        """
        _response = self._raw_client.delete_actions_cache_by_id(owner, repo, cache_id, request_options=request_options)
        return _response.data

    def get_actions_cache_usage(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsCacheUsage:
        """
        Gets GitHub Actions cache usage for a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsCacheUsage
            Successfully retrieved cache usage

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.cache.get_actions_cache_usage(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.get_actions_cache_usage(owner, repo, request_options=request_options)
        return _response.data


class AsyncCacheClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCacheClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCacheClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCacheClient
        """
        return self._raw_client

    async def list_actions_caches(
        self,
        owner: str,
        repo: str,
        *,
        ref: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        sort: typing.Optional[ListActionsCachesRequestSort] = None,
        direction: typing.Optional[ListActionsCachesRequestDirection] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListActionsCachesResponse:
        """
        Lists the GitHub Actions caches for a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        ref : typing.Optional[str]

        key : typing.Optional[str]

        sort : typing.Optional[ListActionsCachesRequestSort]

        direction : typing.Optional[ListActionsCachesRequestDirection]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListActionsCachesResponse
            Successfully retrieved caches

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cache.list_actions_caches(
                owner="owner",
                repo="repo",
                ref="example_value",
                key="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_actions_caches(
            owner,
            repo,
            ref=ref,
            key=key,
            sort=sort,
            direction=direction,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data

    async def delete_actions_cache_by_key(
        self,
        owner: str,
        repo: str,
        *,
        key: str,
        ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes one or more GitHub Actions caches for a repository, using a complete cache key.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        key : str

        ref : typing.Optional[str]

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
            await client.cache.delete_actions_cache_by_key(
                owner="owner",
                repo="repo",
                key="example_value",
                ref="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_actions_cache_by_key(
            owner, repo, key=key, ref=ref, request_options=request_options
        )
        return _response.data

    async def delete_actions_cache_by_id(
        self, owner: str, repo: str, cache_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a GitHub Actions cache for a repository, using a cache ID.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        cache_id : int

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
            await client.cache.delete_actions_cache_by_id(
                owner="owner",
                repo="repo",
                cache_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_actions_cache_by_id(
            owner, repo, cache_id, request_options=request_options
        )
        return _response.data

    async def get_actions_cache_usage(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionsCacheUsage:
        """
        Gets GitHub Actions cache usage for a repository.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionsCacheUsage
            Successfully retrieved cache usage

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cache.get_actions_cache_usage(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_actions_cache_usage(owner, repo, request_options=request_options)
        return _response.data
