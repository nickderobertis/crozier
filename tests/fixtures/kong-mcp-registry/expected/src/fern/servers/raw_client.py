

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.server_list import ServerList
from ..types.server_response import ServerResponse
from pydantic import ValidationError


class RawServersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_mcp_servers(
        self,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        updated_since: typing.Optional[dt.datetime] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ServerList]:
        """
        Returns a list of all registered MCP servers

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor for retrieving next set of results.

            Cursors are opaque strings returned in the `metadata.nextCursor` field of paginated responses. Always use the exact cursor value returned by the API.

        limit : typing.Optional[int]
            Maximum number of items to return

        search : typing.Optional[str]
            Search servers by name (substring match)

        updated_since : typing.Optional[dt.datetime]
            Filter servers updated since timestamp (RFC3339 datetime)

        version : typing.Optional[str]
            Filter by version ('latest' for latest version, or an exact version like '1.2.3')

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerList]
            A list of MCP servers
        """
        _response = self._client_wrapper.httpx_client.request(
            "v0.1/servers",
            method="GET",
            params={
                "cursor": cursor,
                "limit": limit,
                "search": search,
                "updated_since": serialize_datetime(updated_since) if updated_since is not None else None,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerList,
                    parse_obj_as(
                        type_=ServerList,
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

    def list_all_versions_of_an_mcp_server(
        self, server_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServerList]:
        """
        Returns all available versions for a specific MCP server, ordered by publication date (newest first)

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerList]
            A list of all versions for the server
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerList,
                    parse_obj_as(
                        type_=ServerList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_specific_mcp_server_version(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServerResponse]:
        """
        Returns detailed information about a specific version of an MCP server. Use the special version `latest` to get the latest version.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to retrieve (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerResponse]
            Detailed server information
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions/{encode_path_param(version)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerResponse,
                    parse_obj_as(
                        type_=ServerResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawServersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_mcp_servers(
        self,
        *,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        updated_since: typing.Optional[dt.datetime] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ServerList]:
        """
        Returns a list of all registered MCP servers

        Parameters
        ----------
        cursor : typing.Optional[str]
            Pagination cursor for retrieving next set of results.

            Cursors are opaque strings returned in the `metadata.nextCursor` field of paginated responses. Always use the exact cursor value returned by the API.

        limit : typing.Optional[int]
            Maximum number of items to return

        search : typing.Optional[str]
            Search servers by name (substring match)

        updated_since : typing.Optional[dt.datetime]
            Filter servers updated since timestamp (RFC3339 datetime)

        version : typing.Optional[str]
            Filter by version ('latest' for latest version, or an exact version like '1.2.3')

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerList]
            A list of MCP servers
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v0.1/servers",
            method="GET",
            params={
                "cursor": cursor,
                "limit": limit,
                "search": search,
                "updated_since": serialize_datetime(updated_since) if updated_since is not None else None,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerList,
                    parse_obj_as(
                        type_=ServerList,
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

    async def list_all_versions_of_an_mcp_server(
        self, server_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServerList]:
        """
        Returns all available versions for a specific MCP server, ordered by publication date (newest first)

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerList]
            A list of all versions for the server
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerList,
                    parse_obj_as(
                        type_=ServerList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_specific_mcp_server_version(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServerResponse]:
        """
        Returns detailed information about a specific version of an MCP server. Use the special version `latest` to get the latest version.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to retrieve (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerResponse]
            Detailed server information
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions/{encode_path_param(version)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerResponse,
                    parse_obj_as(
                        type_=ServerResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
