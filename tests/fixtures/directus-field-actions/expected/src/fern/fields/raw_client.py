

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
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.create_field_request_meta import CreateFieldRequestMeta
from .types.create_field_request_schema import CreateFieldRequestSchema
from .types.create_field_response import CreateFieldResponse
from .types.get_collection_field_response import GetCollectionFieldResponse
from .types.get_collection_fields_response import GetCollectionFieldsResponse
from .types.get_fields_response import GetFieldsResponse
from .types.update_field_request_meta import UpdateFieldRequestMeta
from .types.update_field_request_schema import UpdateFieldRequestSchema
from .types.update_field_response import UpdateFieldResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFieldsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_fields(
        self,
        *,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetFieldsResponse]:
        """
        Returns a list of the fields available in the project.

        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFieldsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "fields",
            method="GET",
            params={
                "limit": limit,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFieldsResponse,
                    parse_obj_as(
                        type_=GetFieldsResponse,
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

    def get_collection_fields(
        self,
        collection: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCollectionFieldsResponse]:
        """
        Returns a list of the fields available in the given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCollectionFieldsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}",
            method="GET",
            params={
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionFieldsResponse,
                    parse_obj_as(
                        type_=GetCollectionFieldsResponse,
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

    def create_field(
        self,
        collection: str,
        *,
        field: str,
        type: str,
        schema: typing.Optional[CreateFieldRequestSchema] = OMIT,
        meta: typing.Optional[CreateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateFieldResponse]:
        """
        Create a new field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        field : str
            Unique name of the field. Field name is unique within the collection.

        type : str
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[CreateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[CreateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateFieldResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}",
            method="POST",
            json={
                "field": field,
                "type": type,
                "schema": convert_and_respect_annotation_metadata(
                    object_=schema, annotation=CreateFieldRequestSchema, direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Optional[CreateFieldRequestMeta], direction="write"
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
                    CreateFieldResponse,
                    parse_obj_as(
                        type_=CreateFieldResponse,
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

    def get_collection_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetCollectionFieldResponse]:
        """
        Retrieves the details of a single field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCollectionFieldResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionFieldResponse,
                    parse_obj_as(
                        type_=GetCollectionFieldResponse,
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

    def delete_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def update_field(
        self,
        collection: str,
        id: str,
        *,
        field: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        schema: typing.Optional[UpdateFieldRequestSchema] = OMIT,
        meta: typing.Optional[UpdateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateFieldResponse]:
        """
        Update an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        field : typing.Optional[str]
            Unique name of the field. Field name is unique within the collection.

        type : typing.Optional[str]
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[UpdateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[UpdateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateFieldResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}/{encode_path_param(id)}",
            method="PATCH",
            json={
                "field": field,
                "type": type,
                "schema": convert_and_respect_annotation_metadata(
                    object_=schema, annotation=UpdateFieldRequestSchema, direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Optional[UpdateFieldRequestMeta], direction="write"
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
                    UpdateFieldResponse,
                    parse_obj_as(
                        type_=UpdateFieldResponse,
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


class AsyncRawFieldsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_fields(
        self,
        *,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetFieldsResponse]:
        """
        Returns a list of the fields available in the project.

        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFieldsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "fields",
            method="GET",
            params={
                "limit": limit,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFieldsResponse,
                    parse_obj_as(
                        type_=GetFieldsResponse,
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

    async def get_collection_fields(
        self,
        collection: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCollectionFieldsResponse]:
        """
        Returns a list of the fields available in the given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCollectionFieldsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}",
            method="GET",
            params={
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionFieldsResponse,
                    parse_obj_as(
                        type_=GetCollectionFieldsResponse,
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

    async def create_field(
        self,
        collection: str,
        *,
        field: str,
        type: str,
        schema: typing.Optional[CreateFieldRequestSchema] = OMIT,
        meta: typing.Optional[CreateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateFieldResponse]:
        """
        Create a new field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        field : str
            Unique name of the field. Field name is unique within the collection.

        type : str
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[CreateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[CreateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateFieldResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}",
            method="POST",
            json={
                "field": field,
                "type": type,
                "schema": convert_and_respect_annotation_metadata(
                    object_=schema, annotation=CreateFieldRequestSchema, direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Optional[CreateFieldRequestMeta], direction="write"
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
                    CreateFieldResponse,
                    parse_obj_as(
                        type_=CreateFieldResponse,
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

    async def get_collection_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetCollectionFieldResponse]:
        """
        Retrieves the details of a single field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCollectionFieldResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionFieldResponse,
                    parse_obj_as(
                        type_=GetCollectionFieldResponse,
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

    async def delete_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def update_field(
        self,
        collection: str,
        id: str,
        *,
        field: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        schema: typing.Optional[UpdateFieldRequestSchema] = OMIT,
        meta: typing.Optional[UpdateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateFieldResponse]:
        """
        Update an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        field : typing.Optional[str]
            Unique name of the field. Field name is unique within the collection.

        type : typing.Optional[str]
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[UpdateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[UpdateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateFieldResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"fields/{encode_path_param(collection)}/{encode_path_param(id)}",
            method="PATCH",
            json={
                "field": field,
                "type": type,
                "schema": convert_and_respect_annotation_metadata(
                    object_=schema, annotation=UpdateFieldRequestSchema, direction="write"
                ),
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=typing.Optional[UpdateFieldRequestMeta], direction="write"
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
                    UpdateFieldResponse,
                    parse_obj_as(
                        type_=UpdateFieldResponse,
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
