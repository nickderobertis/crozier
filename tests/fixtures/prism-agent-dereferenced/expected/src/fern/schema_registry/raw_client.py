

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.credential_schema_response import CredentialSchemaResponse
from ..types.credential_schema_response_page import CredentialSchemaResponsePage
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSchemaRegistryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def lookup_schemas_by_query(
        self,
        *,
        author: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialSchemaResponsePage]:
        """
        Lookup schemas by `author`, `name`, `tags` parameters and control the pagination by `offset` and `limit` parameters

        Parameters
        ----------
        author : typing.Optional[str]

        name : typing.Optional[str]

        version : typing.Optional[str]

        tags : typing.Optional[str]

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        order : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialSchemaResponsePage]
            Collection of CredentialSchema records.
        """
        _response = self._client_wrapper.httpx_client.request(
            "schema-registry/schemas",
            method="GET",
            params={
                "author": author,
                "name": name,
                "version": version,
                "tags": tags,
                "offset": offset,
                "limit": limit,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialSchemaResponsePage,
                    parse_obj_as(
                        type_=CredentialSchemaResponsePage,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def create_schema(
        self,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialSchemaResponse]:
        """
        Create the new credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialSchemaResponse]
            The new credential schema record is successfully created
        """
        _response = self._client_wrapper.httpx_client.request(
            "schema-registry/schemas",
            method="POST",
            json={
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "schema": schema,
                "tags": tags,
                "author": author,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialSchemaResponse,
                    parse_obj_as(
                        type_=CredentialSchemaResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def update_schema(
        self,
        author_: str,
        id: str,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialSchemaResponse]:
        """
        Publish the new version of the credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        author_ : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        id : str
            A locally unique identifier to address the schema. UUID is generated by the backend.

        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialSchemaResponse]
            The credential schema record is successfully updated
        """
        _response = self._client_wrapper.httpx_client.request(
            f"schema-registry/{encode_path_param(author_)}/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "schema": schema,
                "tags": tags,
                "author": author,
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
                    CredentialSchemaResponse,
                    parse_obj_as(
                        type_=CredentialSchemaResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_schema_by_id(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CredentialSchemaResponse]:
        """
        Fetch the credential schema by the unique identifier

        Parameters
        ----------
        guid : str
            Globally unique identifier of the credential schema record

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialSchemaResponse]
            CredentialSchema found by `guid`
        """
        _response = self._client_wrapper.httpx_client.request(
            f"schema-registry/schemas/{encode_path_param(guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialSchemaResponse,
                    parse_obj_as(
                        type_=CredentialSchemaResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def test(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[str]:
        """
        Trace the request input from the point of view of the server

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]

        """
        _response = self._client_wrapper.httpx_client.request(
            "schema-registry/test",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawSchemaRegistryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def lookup_schemas_by_query(
        self,
        *,
        author: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        tags: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialSchemaResponsePage]:
        """
        Lookup schemas by `author`, `name`, `tags` parameters and control the pagination by `offset` and `limit` parameters

        Parameters
        ----------
        author : typing.Optional[str]

        name : typing.Optional[str]

        version : typing.Optional[str]

        tags : typing.Optional[str]

        offset : typing.Optional[int]

        limit : typing.Optional[int]

        order : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialSchemaResponsePage]
            Collection of CredentialSchema records.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "schema-registry/schemas",
            method="GET",
            params={
                "author": author,
                "name": name,
                "version": version,
                "tags": tags,
                "offset": offset,
                "limit": limit,
                "order": order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialSchemaResponsePage,
                    parse_obj_as(
                        type_=CredentialSchemaResponsePage,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def create_schema(
        self,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialSchemaResponse]:
        """
        Create the new credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialSchemaResponse]
            The new credential schema record is successfully created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "schema-registry/schemas",
            method="POST",
            json={
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "schema": schema,
                "tags": tags,
                "author": author,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialSchemaResponse,
                    parse_obj_as(
                        type_=CredentialSchemaResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def update_schema(
        self,
        author_: str,
        id: str,
        *,
        name: str,
        version: str,
        type: str,
        schema: typing.Any,
        author: str,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialSchemaResponse]:
        """
        Publish the new version of the credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.

        Parameters
        ----------
        author_ : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        id : str
            A locally unique identifier to address the schema. UUID is generated by the backend.

        name : str
            A human-readable name for the credential schema. A piece of Metadata.

        version : str
            Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.

        type : str
            This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.

        schema : typing.Any

        author : str
            DID of the identity which authored the credential schema. A piece of Metadata.

        description : typing.Optional[str]
            A human-readable description of the credential schema

        tags : typing.Optional[typing.Sequence[str]]
            Tokens that allow to lookup and filter the credential schema records.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialSchemaResponse]
            The credential schema record is successfully updated
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"schema-registry/{encode_path_param(author_)}/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "schema": schema,
                "tags": tags,
                "author": author,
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
                    CredentialSchemaResponse,
                    parse_obj_as(
                        type_=CredentialSchemaResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_schema_by_id(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CredentialSchemaResponse]:
        """
        Fetch the credential schema by the unique identifier

        Parameters
        ----------
        guid : str
            Globally unique identifier of the credential schema record

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialSchemaResponse]
            CredentialSchema found by `guid`
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"schema-registry/schemas/{encode_path_param(guid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialSchemaResponse,
                    parse_obj_as(
                        type_=CredentialSchemaResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def test(self, *, request_options: typing.Optional[RequestOptions] = None) -> AsyncHttpResponse[str]:
        """
        Trace the request input from the point of view of the server

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "schema-registry/test",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
