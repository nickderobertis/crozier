

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.release_detail import ReleaseDetail
from ..types.release_list import ReleaseList
from pydantic import ValidationError


class RawReleasesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_releases(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReleaseList]:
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
        HttpResponse[ReleaseList]
            The app's releases.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/releases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseList,
                    parse_obj_as(
                        type_=ReleaseList,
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

    def get_release(
        self, slug: str, tag: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReleaseDetail]:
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
        HttpResponse[ReleaseDetail]
            The release and its deploys.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/releases/{encode_path_param(tag)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseDetail,
                    parse_obj_as(
                        type_=ReleaseDetail,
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


class AsyncRawReleasesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_releases(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReleaseList]:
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
        AsyncHttpResponse[ReleaseList]
            The app's releases.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/releases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseList,
                    parse_obj_as(
                        type_=ReleaseList,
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

    async def get_release(
        self, slug: str, tag: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReleaseDetail]:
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
        AsyncHttpResponse[ReleaseDetail]
            The release and its deploys.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/releases/{encode_path_param(tag)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseDetail,
                    parse_obj_as(
                        type_=ReleaseDetail,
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
