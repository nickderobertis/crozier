

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.release_detail import ReleaseDetail
from ..types.release_list import ReleaseList
from .raw_client import AsyncRawReleasesClient, RawReleasesClient


class ReleasesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReleasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReleasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReleasesClient
        """
        return self._raw_client

    def list_releases(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> ReleaseList:
        """
        Answers every release of the app, newest first, in one answer without
        pages.

        A release is recorded when a tag that starts with `v` is pushed to the app's
        repository.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseList
            The app's releases.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.releases.list_releases(
            slug="hello-20417",
        )
        """
        _response = self._raw_client.list_releases(slug, request_options=request_options)
        return _response.data

    def get_release(
        self, slug: str, tag: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseDetail:
        """
        Answers one release of the app by its tag, with the deploys it names in
        full.

        `source_deploy` is the preview of its commit, and `deploy` is the deploy that
        serves it. Each of the two is absent until the release has one.

        Refusals:

        - `release_not_found` (404): the app has no release for the tag. `details.tag` names the tag.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        tag : str
            The release's tag, as it was pushed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseDetail
            The release and its deploys.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.releases.get_release(
            slug="hello-20417",
            tag="v1.0.0",
        )
        """
        _response = self._raw_client.get_release(slug, tag, request_options=request_options)
        return _response.data


class AsyncReleasesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReleasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReleasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReleasesClient
        """
        return self._raw_client

    async def list_releases(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> ReleaseList:
        """
        Answers every release of the app, newest first, in one answer without
        pages.

        A release is recorded when a tag that starts with `v` is pushed to the app's
        repository.

        Refusals:

        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseList
            The app's releases.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.releases.list_releases(
                slug="hello-20417",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_releases(slug, request_options=request_options)
        return _response.data

    async def get_release(
        self, slug: str, tag: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseDetail:
        """
        Answers one release of the app by its tag, with the deploys it names in
        full.

        `source_deploy` is the preview of its commit, and `deploy` is the deploy that
        serves it. Each of the two is absent until the release has one.

        Refusals:

        - `release_not_found` (404): the app has no release for the tag. `details.tag` names the tag.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        tag : str
            The release's tag, as it was pushed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseDetail
            The release and its deploys.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.releases.get_release(
                slug="hello-20417",
                tag="v1.0.0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_release(slug, tag, request_options=request_options)
        return _response.data
