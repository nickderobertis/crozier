

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.not_implemented_error import NotImplementedError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.icon import Icon
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.not_implemented_error_body import NotImplementedErrorBody
from ..types.package import Package
from ..types.remote_transport import RemoteTransport
from ..types.repository import Repository
from ..types.server_detail_meta import ServerDetailMeta
from ..types.server_response import ServerResponse
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPublishClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def update_specific_mcp_server_version_optional(
        self,
        server_name: str,
        version_: str,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ServerResponse]:
        """
        Update a specific version of an MCP server in the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the update mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version_ : str
            URL-encoded version to update (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerResponse]
            Successfully updated server version
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions/{encode_path_param(version_)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "title": title,
                "repository": convert_and_respect_annotation_metadata(
                    object_=repository, annotation=Repository, direction="write"
                ),
                "version": version,
                "websiteUrl": website_url,
                "icons": convert_and_respect_annotation_metadata(
                    object_=icons, annotation=typing.Sequence[Icon], direction="write"
                ),
                "$schema": schema,
                "packages": convert_and_respect_annotation_metadata(
                    object_=packages, annotation=typing.Sequence[Package], direction="write"
                ),
                "remotes": convert_and_respect_annotation_metadata(
                    object_=remotes, annotation=typing.Sequence[RemoteTransport], direction="write"
                ),
                "_meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=ServerDetailMeta, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotImplementedErrorBody,
                        parse_obj_as(
                            type_=NotImplementedErrorBody,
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

    def delete_specific_mcp_server_version_optional(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServerResponse]:
        """
        Delete a specific version of an MCP server from the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the deletion mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to delete (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerResponse]
            Successfully deleted server version
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions/{encode_path_param(version)}",
            method="DELETE",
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotImplementedErrorBody,
                        parse_obj_as(
                            type_=NotImplementedErrorBody,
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

    def publish_mcp_server_optional(
        self,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ServerResponse]:
        """
        Publish a new MCP server to the registry or update an existing one.

        **Note**: This endpoint is optional for registry implementations. Read-only registries may not provide this functionality.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerResponse]
            Successfully published server
        """
        _response = self._client_wrapper.httpx_client.request(
            "v0.1/publish",
            method="POST",
            json={
                "name": name,
                "description": description,
                "title": title,
                "repository": convert_and_respect_annotation_metadata(
                    object_=repository, annotation=Repository, direction="write"
                ),
                "version": version,
                "websiteUrl": website_url,
                "icons": convert_and_respect_annotation_metadata(
                    object_=icons, annotation=typing.Sequence[Icon], direction="write"
                ),
                "$schema": schema,
                "packages": convert_and_respect_annotation_metadata(
                    object_=packages, annotation=typing.Sequence[Package], direction="write"
                ),
                "remotes": convert_and_respect_annotation_metadata(
                    object_=remotes, annotation=typing.Sequence[RemoteTransport], direction="write"
                ),
                "_meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=ServerDetailMeta, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotImplementedErrorBody,
                        parse_obj_as(
                            type_=NotImplementedErrorBody,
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


class AsyncRawPublishClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def update_specific_mcp_server_version_optional(
        self,
        server_name: str,
        version_: str,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ServerResponse]:
        """
        Update a specific version of an MCP server in the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the update mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version_ : str
            URL-encoded version to update (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerResponse]
            Successfully updated server version
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions/{encode_path_param(version_)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "title": title,
                "repository": convert_and_respect_annotation_metadata(
                    object_=repository, annotation=Repository, direction="write"
                ),
                "version": version,
                "websiteUrl": website_url,
                "icons": convert_and_respect_annotation_metadata(
                    object_=icons, annotation=typing.Sequence[Icon], direction="write"
                ),
                "$schema": schema,
                "packages": convert_and_respect_annotation_metadata(
                    object_=packages, annotation=typing.Sequence[Package], direction="write"
                ),
                "remotes": convert_and_respect_annotation_metadata(
                    object_=remotes, annotation=typing.Sequence[RemoteTransport], direction="write"
                ),
                "_meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=ServerDetailMeta, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotImplementedErrorBody,
                        parse_obj_as(
                            type_=NotImplementedErrorBody,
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

    async def delete_specific_mcp_server_version_optional(
        self, server_name: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServerResponse]:
        """
        Delete a specific version of an MCP server from the registry.

        **Note**: This endpoint is optional for registry implementations and is not implemented by the official MCP registry. It is included in the specification to standardize the deletion mechanism for registry implementations that choose to support it.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        server_name : str
            URL-encoded server name (e.g., "com.example%2Fmy-server")

        version : str
            URL-encoded version to delete (e.g., "1.0.0" or "1.0.0%2B20130313144700" for versions with build metadata)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerResponse]
            Successfully deleted server version
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0.1/servers/{encode_path_param(server_name)}/versions/{encode_path_param(version)}",
            method="DELETE",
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotImplementedErrorBody,
                        parse_obj_as(
                            type_=NotImplementedErrorBody,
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

    async def publish_mcp_server_optional(
        self,
        *,
        name: str,
        description: str,
        version: str,
        title: typing.Optional[str] = OMIT,
        repository: typing.Optional[Repository] = OMIT,
        website_url: typing.Optional[str] = OMIT,
        icons: typing.Optional[typing.Sequence[Icon]] = OMIT,
        schema: typing.Optional[str] = OMIT,
        packages: typing.Optional[typing.Sequence[Package]] = OMIT,
        remotes: typing.Optional[typing.Sequence[RemoteTransport]] = OMIT,
        meta: typing.Optional[ServerDetailMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ServerResponse]:
        """
        Publish a new MCP server to the registry or update an existing one.

        **Note**: This endpoint is optional for registry implementations. Read-only registries may not provide this functionality.

        Authentication mechanism is registry-specific and may vary between implementations.

        Parameters
        ----------
        name : str
            Server name in reverse-DNS format. Must contain exactly one forward slash separating namespace from server name.

        description : str
            Clear human-readable explanation of server functionality. Should focus on capabilities, not implementation details.

        version : str
            Version string for this server. SHOULD follow semantic versioning (e.g., '1.0.2', '2.1.0-alpha'). Equivalent of Implementation.version in MCP specification. Non-semantic versions are allowed but may not sort predictably. Version ranges are rejected (e.g., '^1.2.3', '~1.2.3', '>=1.2.3', '1.x', '1.*').

        title : typing.Optional[str]
            Optional human-readable title or display name for the MCP server. MCP subregistries or clients MAY choose to use this for display purposes.

        repository : typing.Optional[Repository]
            Optional repository metadata for the MCP server source code. Recommended for transparency and security inspection.

        website_url : typing.Optional[str]
            Optional URL to the server's homepage, documentation, or project website. This provides a central link for users to learn more about the server. Particularly useful when the server has custom installation instructions or setup requirements.

        icons : typing.Optional[typing.Sequence[Icon]]
            Optional set of sized icons that the client can display in a user interface. Clients that support rendering icons MUST support at least the following MIME types: image/png and image/jpeg (safe, universal compatibility). Clients SHOULD also support: image/svg+xml (scalable but requires security precautions) and image/webp (modern, efficient format).

        schema : typing.Optional[str]
            JSON Schema URI for this server.json format

        packages : typing.Optional[typing.Sequence[Package]]

        remotes : typing.Optional[typing.Sequence[RemoteTransport]]

        meta : typing.Optional[ServerDetailMeta]
            Extension metadata using reverse DNS namespacing for vendor-specific data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerResponse]
            Successfully published server
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v0.1/publish",
            method="POST",
            json={
                "name": name,
                "description": description,
                "title": title,
                "repository": convert_and_respect_annotation_metadata(
                    object_=repository, annotation=Repository, direction="write"
                ),
                "version": version,
                "websiteUrl": website_url,
                "icons": convert_and_respect_annotation_metadata(
                    object_=icons, annotation=typing.Sequence[Icon], direction="write"
                ),
                "$schema": schema,
                "packages": convert_and_respect_annotation_metadata(
                    object_=packages, annotation=typing.Sequence[Package], direction="write"
                ),
                "remotes": convert_and_respect_annotation_metadata(
                    object_=remotes, annotation=typing.Sequence[RemoteTransport], direction="write"
                ),
                "_meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=ServerDetailMeta, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotImplementedErrorBody,
                        parse_obj_as(
                            type_=NotImplementedErrorBody,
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
