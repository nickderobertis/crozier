

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deploy import Deploy
from ..types.deploy_list import DeployList
from ..types.open_app import OpenApp
from .raw_client import AsyncRawDeploysClient, RawDeploysClient


class DeploysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeploysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeploysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeploysClient
        """
        return self._raw_client

    def list_deploys(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> DeployList:
        """
        Answers every deploy of the app, newest first, each with its components, in
        one answer without pages.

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
        DeployList
            The app's deploys.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deploys.list_deploys(
            slug="hello-20417",
        )
        """
        _response = self._raw_client.list_deploys(slug, request_options=request_options)
        return _response.data

    def get_app_deploy(self, slug: str, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Deploy:
        """
        Answers one deploy of the app by its full id.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, or names a deploy of another app. `details.deploy_id` names the id.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        id : str
            The deploy's id, a UUID in full.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deploy
            The deploy.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deploys.get_app_deploy(
            slug="hello-20417",
            id="id",
        )
        """
        _response = self._raw_client.get_app_deploy(slug, id, request_options=request_options)
        return _response.data

    def get_deploy_thumbnail(
        self,
        slug: str,
        id: str,
        *,
        width: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Answers a screenshot of the deploy's front page as WebP, 1280 by 800
        pixels, or 640 by 400 with `width=640`. The deploy's `thumbnail` member
        names this path once the screenshot is taken, a moment after the
        deploy is ready.

        With a bearer, it is any read of the app: the slug is among the apps of
        the account or organization the token acts in, and `app.read` decides,
        so the owner reads the screenshot of a private or unpublished app.
        Without one, nobody is asked: the slug is among every account's apps,
        and the screenshot is answered only while the address the deploy serves
        is `public` or `unlisted` and the app is published, the way the
        address itself is served. Reads without a bearer are limited to 120 a
        minute from one address.

        With a bearer the answer is `Cache-Control: private, max-age=86400`;
        without one, `public, max-age=3600`, so an address made private stops
        being served from a shared cache within the hour. The `ETag` names
        when the screenshot was taken: a screenshot taken again, after the
        capture improves, answers a new `ETag` at the same path, and the old
        one is answered until the new one is ready.

        Refusals:

        - `invalid_request` (400): `width` is neither `640` nor `1280`. `details.field` is `width`.
        - `app_not_found` (404): the slug or id names no app, an app the caller may not read, or, without a bearer, an app that is private, unpublished, or whose deploy's address is private. The answers are the same, so the route tells no one that an app exists.
        - `thumbnail_not_found` (404): the id names no deploy of the app, or the deploy has no screenshot. `details.deploy_id` names the id, and `details.thumbnail_status` and `details.reason` say why when the deploy exists.
        - `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
        - `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        id : str
            The deploy's id, a UUID in full.

        width : typing.Optional[int]
            The image's width, `1280` or `640`; 1280 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            The screenshot.
        """
        with self._raw_client.get_deploy_thumbnail(slug, id, width=width, request_options=request_options) as r:
            yield from r.data

    def get_deploy(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Deploy:
        """
        Answers one deploy by its full id, without the slug of its app, when the
        app is the caller's to read.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account, or names a deploy of an app the caller may not read. `details.deploy_id` names the id. The answers are the same, so the route tells a caller nothing of an app it may not read.

        Parameters
        ----------
        id : str
            The deploy's id, a UUID in full.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deploy
            The deploy.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deploys.get_deploy(
            id="id",
        )
        """
        _response = self._raw_client.get_deploy(id, request_options=request_options)
        return _response.data

    def get_deploy_app(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> OpenApp:
        """
        Answers the app a deploy belongs to: its id, slug, name and address
        now (`OpenApp`). A copy that kept a deploy and the slug its app had
        then, such as a shared conversation's from before records kept an
        app's id, reads the app's current address by it after a rename.

        With a bearer it answers a deploy of an app the caller may read, as
        the read of a deploy does. Without one it answers only a deploy of an
        app anyone with its address may open, public or unlisted and
        published, among every account's apps. Reads without a bearer are
        limited to 120 a minute from one address, counted with those of an
        app without a bearer and of an app's pictures, and no cache keeps
        the answer.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account or of an app the caller may not read; without a bearer, also a deploy of an app that is private or unpublished. `details.deploy_id` names the id. Each answers the same, so the route tells no one a private app exists.
        - `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
        - `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.

        Parameters
        ----------
        id : str
            The deploy's id, a UUID in full.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenApp
            The app the deploy belongs to, with the members of it anyone may read.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deploys.get_deploy_app(
            id="id",
        )
        """
        _response = self._raw_client.get_deploy_app(id, request_options=request_options)
        return _response.data


class AsyncDeploysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeploysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeploysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeploysClient
        """
        return self._raw_client

    async def list_deploys(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> DeployList:
        """
        Answers every deploy of the app, newest first, each with its components, in
        one answer without pages.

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
        DeployList
            The app's deploys.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deploys.list_deploys(
                slug="hello-20417",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_deploys(slug, request_options=request_options)
        return _response.data

    async def get_app_deploy(
        self, slug: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Deploy:
        """
        Answers one deploy of the app by its full id.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, or names a deploy of another app. `details.deploy_id` names the id.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        id : str
            The deploy's id, a UUID in full.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deploy
            The deploy.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deploys.get_app_deploy(
                slug="hello-20417",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_app_deploy(slug, id, request_options=request_options)
        return _response.data

    async def get_deploy_thumbnail(
        self,
        slug: str,
        id: str,
        *,
        width: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Answers a screenshot of the deploy's front page as WebP, 1280 by 800
        pixels, or 640 by 400 with `width=640`. The deploy's `thumbnail` member
        names this path once the screenshot is taken, a moment after the
        deploy is ready.

        With a bearer, it is any read of the app: the slug is among the apps of
        the account or organization the token acts in, and `app.read` decides,
        so the owner reads the screenshot of a private or unpublished app.
        Without one, nobody is asked: the slug is among every account's apps,
        and the screenshot is answered only while the address the deploy serves
        is `public` or `unlisted` and the app is published, the way the
        address itself is served. Reads without a bearer are limited to 120 a
        minute from one address.

        With a bearer the answer is `Cache-Control: private, max-age=86400`;
        without one, `public, max-age=3600`, so an address made private stops
        being served from a shared cache within the hour. The `ETag` names
        when the screenshot was taken: a screenshot taken again, after the
        capture improves, answers a new `ETag` at the same path, and the old
        one is answered until the new one is ready.

        Refusals:

        - `invalid_request` (400): `width` is neither `640` nor `1280`. `details.field` is `width`.
        - `app_not_found` (404): the slug or id names no app, an app the caller may not read, or, without a bearer, an app that is private, unpublished, or whose deploy's address is private. The answers are the same, so the route tells no one that an app exists.
        - `thumbnail_not_found` (404): the id names no deploy of the app, or the deploy has no screenshot. `details.deploy_id` names the id, and `details.thumbnail_status` and `details.reason` say why when the deploy exists.
        - `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
        - `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.

        Parameters
        ----------
        slug : str
            The app's slug or its id.

        id : str
            The deploy's id, a UUID in full.

        width : typing.Optional[int]
            The image's width, `1280` or `640`; 1280 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            The screenshot.
        """
        async with self._raw_client.get_deploy_thumbnail(slug, id, width=width, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_deploy(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Deploy:
        """
        Answers one deploy by its full id, without the slug of its app, when the
        app is the caller's to read.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account, or names a deploy of an app the caller may not read. `details.deploy_id` names the id. The answers are the same, so the route tells a caller nothing of an app it may not read.

        Parameters
        ----------
        id : str
            The deploy's id, a UUID in full.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deploy
            The deploy.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deploys.get_deploy(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_deploy(id, request_options=request_options)
        return _response.data

    async def get_deploy_app(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> OpenApp:
        """
        Answers the app a deploy belongs to: its id, slug, name and address
        now (`OpenApp`). A copy that kept a deploy and the slug its app had
        then, such as a shared conversation's from before records kept an
        app's id, reads the app's current address by it after a rename.

        With a bearer it answers a deploy of an app the caller may read, as
        the read of a deploy does. Without one it answers only a deploy of an
        app anyone with its address may open, public or unlisted and
        published, among every account's apps. Reads without a bearer are
        limited to 120 a minute from one address, counted with those of an
        app without a bearer and of an app's pictures, and no cache keeps
        the answer.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account or of an app the caller may not read; without a bearer, also a deploy of an app that is private or unpublished. `details.deploy_id` names the id. Each answers the same, so the route tells no one a private app exists.
        - `rate_limited` (429): more than 120 reads without a bearer from one address in a minute.
        - `unauthenticated` (401): a bearer was sent and failed verification. It is never read as no credential.

        Parameters
        ----------
        id : str
            The deploy's id, a UUID in full.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenApp
            The app the deploy belongs to, with the members of it anyone may read.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deploys.get_deploy_app(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_deploy_app(id, request_options=request_options)
        return _response.data
