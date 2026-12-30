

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
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.google_type_color import GoogleTypeColor
from ..types.settlement_v1get_tags_by_ids_response import SettlementV1GetTagsByIdsResponse
from ..types.settlement_v1get_tags_response import SettlementV1GetTagsResponse
from ..types.settlement_v1settlement_tag import SettlementV1SettlementTag
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettlementtagserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def gettags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1GetTagsResponse]:
        """
        List all tags.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettlementV1GetTagsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settlements/tags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetTagsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetTagsResponse,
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

    def createtag(
        self,
        *,
        name: str,
        color: GoogleTypeColor,
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementV1SettlementTag]:
        """
        Create a new tag. Requires tags:create privilege.

         Errors:
           - INVALID_ARGUMENT (400): invalid tag fields (name, description, or color)
           - PERMISSION_DENIED (403): requires tags:create privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        color : GoogleTypeColor
            Color associated with the tag.

        id : typing.Optional[str]
            Unique identifier for the tag.

        description : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettlementV1SettlementTag]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settlements/tags",
            method="POST",
            json={
                "id": id,
                "name": name,
                "color": convert_and_respect_annotation_metadata(
                    object_=color, annotation=GoogleTypeColor, direction="write"
                ),
                "description": description,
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
                    SettlementV1SettlementTag,
                    parse_obj_as(
                        type_=SettlementV1SettlementTag,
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

    def gettag(
        self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1SettlementTag]:
        """
        Get a tag by ID.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettlementV1SettlementTag]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/tags/{encode_path_param(tag_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1SettlementTag,
                    parse_obj_as(
                        type_=SettlementV1SettlementTag,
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

    def deletetag(
        self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Soft-delete a tag by ID. Requires tags:delete privilege.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - PERMISSION_DENIED (403): requires tags:delete privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settlements/tags/{encode_path_param(tag_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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

    def gettagsbyids(
        self, *, tag_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SettlementV1GetTagsByIdsResponse]:
        """
        Get multiple tags by their IDs in a single batch request.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettlementV1GetTagsByIdsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settlements/tags:batch",
            method="POST",
            json={
                "tag_ids": tag_ids,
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
                    SettlementV1GetTagsByIdsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetTagsByIdsResponse,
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


class AsyncRawSettlementtagserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def gettags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1GetTagsResponse]:
        """
        List all tags.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettlementV1GetTagsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settlements/tags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1GetTagsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetTagsResponse,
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

    async def createtag(
        self,
        *,
        name: str,
        color: GoogleTypeColor,
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementV1SettlementTag]:
        """
        Create a new tag. Requires tags:create privilege.

         Errors:
           - INVALID_ARGUMENT (400): invalid tag fields (name, description, or color)
           - PERMISSION_DENIED (403): requires tags:create privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        color : GoogleTypeColor
            Color associated with the tag.

        id : typing.Optional[str]
            Unique identifier for the tag.

        description : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettlementV1SettlementTag]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settlements/tags",
            method="POST",
            json={
                "id": id,
                "name": name,
                "color": convert_and_respect_annotation_metadata(
                    object_=color, annotation=GoogleTypeColor, direction="write"
                ),
                "description": description,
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
                    SettlementV1SettlementTag,
                    parse_obj_as(
                        type_=SettlementV1SettlementTag,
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

    async def gettag(
        self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1SettlementTag]:
        """
        Get a tag by ID.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettlementV1SettlementTag]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/tags/{encode_path_param(tag_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SettlementV1SettlementTag,
                    parse_obj_as(
                        type_=SettlementV1SettlementTag,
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

    async def deletetag(
        self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Soft-delete a tag by ID. Requires tags:delete privilege.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - PERMISSION_DENIED (403): requires tags:delete privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settlements/tags/{encode_path_param(tag_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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

    async def gettagsbyids(
        self, *, tag_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SettlementV1GetTagsByIdsResponse]:
        """
        Get multiple tags by their IDs in a single batch request.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettlementV1GetTagsByIdsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settlements/tags:batch",
            method="POST",
            json={
                "tag_ids": tag_ids,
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
                    SettlementV1GetTagsByIdsResponse,
                    parse_obj_as(
                        type_=SettlementV1GetTagsByIdsResponse,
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
