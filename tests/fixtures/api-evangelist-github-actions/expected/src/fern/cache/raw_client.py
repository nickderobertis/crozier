

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.actions_cache_usage import ActionsCacheUsage
from .types.list_actions_caches_request_direction import ListActionsCachesRequestDirection
from .types.list_actions_caches_request_sort import ListActionsCachesRequestSort
from .types.list_actions_caches_response import ListActionsCachesResponse
from pydantic import ValidationError


class RawCacheClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[ListActionsCachesResponse]:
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
        HttpResponse[ListActionsCachesResponse]
            Successfully retrieved caches
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/caches",
            method="GET",
            params={
                "ref": ref,
                "key": key,
                "sort": sort,
                "direction": direction,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListActionsCachesResponse,
                    parse_obj_as(
                        type_=ListActionsCachesResponse,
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

    def delete_actions_cache_by_key(
        self,
        owner: str,
        repo: str,
        *,
        key: str,
        ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/caches",
            method="DELETE",
            params={
                "key": key,
                "ref": ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_actions_cache_by_id(
        self, owner: str, repo: str, cache_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/caches/{encode_path_param(cache_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_actions_cache_usage(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionsCacheUsage]:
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
        HttpResponse[ActionsCacheUsage]
            Successfully retrieved cache usage
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/cache/usage",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsCacheUsage,
                    parse_obj_as(
                        type_=ActionsCacheUsage,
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


class AsyncRawCacheClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[ListActionsCachesResponse]:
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
        AsyncHttpResponse[ListActionsCachesResponse]
            Successfully retrieved caches
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/caches",
            method="GET",
            params={
                "ref": ref,
                "key": key,
                "sort": sort,
                "direction": direction,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListActionsCachesResponse,
                    parse_obj_as(
                        type_=ListActionsCachesResponse,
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

    async def delete_actions_cache_by_key(
        self,
        owner: str,
        repo: str,
        *,
        key: str,
        ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/caches",
            method="DELETE",
            params={
                "key": key,
                "ref": ref,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_actions_cache_by_id(
        self, owner: str, repo: str, cache_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/caches/{encode_path_param(cache_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_actions_cache_usage(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionsCacheUsage]:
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
        AsyncHttpResponse[ActionsCacheUsage]
            Successfully retrieved cache usage
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/cache/usage",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionsCacheUsage,
                    parse_obj_as(
                        type_=ActionsCacheUsage,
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
