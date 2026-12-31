

import contextlib
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.deploy import Deploy
from ..types.deploy_list import DeployList
from ..types.open_app import OpenApp
from pydantic import ValidationError


class RawDeploysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_deploys(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeployList]:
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
        HttpResponse[DeployList]
            The app's deploys.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/deploys",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeployList,
                    parse_obj_as(
                        type_=DeployList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_app_deploy(
        self, slug: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Deploy]:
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
        HttpResponse[Deploy]
            The deploy.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/deploys/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Deploy,
                    parse_obj_as(
                        type_=Deploy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.contextmanager
    def get_deploy_thumbnail(
        self,
        slug: str,
        id: str,
        *,
        width: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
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
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            The screenshot.
        """
        with self._client_wrapper.httpx_client.stream(
            f"v1/apps/{encode_path_param(slug)}/deploys/{encode_path_param(id)}/thumbnail",
            method="GET",
            params={
                "width": width,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def get_deploy(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Deploy]:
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
        HttpResponse[Deploy]
            The deploy.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/deploys/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Deploy,
                    parse_obj_as(
                        type_=Deploy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_deploy_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OpenApp]:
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
        HttpResponse[OpenApp]
            The app the deploy belongs to, with the members of it anyone may read.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/deploys/{encode_path_param(id)}/app",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OpenApp,
                    parse_obj_as(
                        type_=OpenApp,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawDeploysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_deploys(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeployList]:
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
        AsyncHttpResponse[DeployList]
            The app's deploys.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/deploys",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeployList,
                    parse_obj_as(
                        type_=DeployList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_app_deploy(
        self, slug: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Deploy]:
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
        AsyncHttpResponse[Deploy]
            The deploy.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/deploys/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Deploy,
                    parse_obj_as(
                        type_=Deploy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.asynccontextmanager
    async def get_deploy_thumbnail(
        self,
        slug: str,
        id: str,
        *,
        width: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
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
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            The screenshot.
        """
        async with self._client_wrapper.httpx_client.stream(
            f"v1/apps/{encode_path_param(slug)}/deploys/{encode_path_param(id)}/thumbnail",
            method="GET",
            params={
                "width": width,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def get_deploy(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Deploy]:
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
        AsyncHttpResponse[Deploy]
            The deploy.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/deploys/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Deploy,
                    parse_obj_as(
                        type_=Deploy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_deploy_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OpenApp]:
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
        AsyncHttpResponse[OpenApp]
            The app the deploy belongs to, with the members of it anyone may read.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/deploys/{encode_path_param(id)}/app",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OpenApp,
                    parse_obj_as(
                        type_=OpenApp,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
