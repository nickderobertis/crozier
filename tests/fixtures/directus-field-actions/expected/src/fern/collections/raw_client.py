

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
from .types.create_collection_response import CreateCollectionResponse
from .types.get_collection_response import GetCollectionResponse
from .types.get_collections_response import GetCollectionsResponse
from .types.update_collection_request_meta import UpdateCollectionRequestMeta
from .types.update_collection_response import UpdateCollectionResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCollectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_collections(
        self,
        *,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCollectionsResponse]:
        """
        Returns a list of the collections available in the project.

        Parameters
        ----------
        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCollectionsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "collections",
            method="GET",
            params={
                "offset": offset,
                "meta": meta,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionsResponse,
                    parse_obj_as(
                        type_=GetCollectionsResponse,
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

    def create_collection(
        self,
        *,
        collection: str,
        fields: typing.Sequence[typing.Dict[str, typing.Any]],
        meta: typing.Optional[str] = None,
        icon: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        display_template: typing.Optional[str] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        translation: typing.Optional[str] = OMIT,
        versioning: typing.Optional[bool] = OMIT,
        archive_field: typing.Optional[str] = OMIT,
        archive_app_filter: typing.Optional[str] = OMIT,
        archive_value: typing.Optional[str] = OMIT,
        unarchive_value: typing.Optional[str] = OMIT,
        sort_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateCollectionResponse]:
        """
        Create a new collection in Directus.

        Parameters
        ----------
        collection : str
            Unique name of the collection.

        fields : typing.Sequence[typing.Dict[str, typing.Any]]
            The fields contained in this collection. See the fields reference for more information. Each individual field requires field, type, and interface to be provided.

        meta : typing.Optional[str]
            What metadata to return in the response.

        icon : typing.Optional[str]
            Name of a Google Material Design Icon that's assigned to this collection.

        note : typing.Optional[str]
            A note describing the collection.

        display_template : typing.Optional[str]
            Text representation of how items from this collection are shown across the system.

        hidden : typing.Optional[bool]
            Whether or not the collection is hidden from the navigation in the admin app.

        singleton : typing.Optional[bool]
            Whether or not the collection is treated as a single object.

        translation : typing.Optional[str]
            Key value pairs of how to show this collection's name in different languages in the admin app.

        versioning : typing.Optional[bool]
            Whether or not Content Versioning is enabled for this collection.

        archive_field : typing.Optional[str]
            What field holds the archive value.

        archive_app_filter : typing.Optional[str]
            What value to use for "archived" items.

        archive_value : typing.Optional[str]
            What value to use to "unarchive" items.

        unarchive_value : typing.Optional[str]
            Whether or not to show the "archived" filter.

        sort_field : typing.Optional[str]
            The sort field in the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "collections",
            method="POST",
            params={
                "meta": meta,
            },
            json={
                "collection": collection,
                "fields": fields,
                "icon": icon,
                "note": note,
                "display_template": display_template,
                "hidden": hidden,
                "singleton": singleton,
                "translation": translation,
                "versioning": versioning,
                "archive_field": archive_field,
                "archive_app_filter": archive_app_filter,
                "archive_value": archive_value,
                "unarchive_value": unarchive_value,
                "sort_field": sort_field,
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
                    CreateCollectionResponse,
                    parse_obj_as(
                        type_=CreateCollectionResponse,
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

    def get_collection(
        self, id: str, *, meta: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetCollectionResponse]:
        """
        Retrieves the details of a single collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}",
            method="GET",
            params={
                "meta": meta,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionResponse,
                    parse_obj_as(
                        type_=GetCollectionResponse,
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

    def delete_collection(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an existing collection. Warning: This will delete the whole collection, including the items within. Proceed with caution.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}",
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

    def update_collection(
        self,
        id: str,
        *,
        meta: typing.Optional[str] = None,
        update_collection_request_meta: typing.Optional[UpdateCollectionRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateCollectionResponse]:
        """
        Update an existing collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        update_collection_request_meta : typing.Optional[UpdateCollectionRequestMeta]
            Metadata of the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}",
            method="PATCH",
            params={
                "meta": meta,
            },
            json={
                "meta": convert_and_respect_annotation_metadata(
                    object_=update_collection_request_meta, annotation=UpdateCollectionRequestMeta, direction="write"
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
                    UpdateCollectionResponse,
                    parse_obj_as(
                        type_=UpdateCollectionResponse,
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


class AsyncRawCollectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_collections(
        self,
        *,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCollectionsResponse]:
        """
        Returns a list of the collections available in the project.

        Parameters
        ----------
        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCollectionsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "collections",
            method="GET",
            params={
                "offset": offset,
                "meta": meta,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionsResponse,
                    parse_obj_as(
                        type_=GetCollectionsResponse,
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

    async def create_collection(
        self,
        *,
        collection: str,
        fields: typing.Sequence[typing.Dict[str, typing.Any]],
        meta: typing.Optional[str] = None,
        icon: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        display_template: typing.Optional[str] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        translation: typing.Optional[str] = OMIT,
        versioning: typing.Optional[bool] = OMIT,
        archive_field: typing.Optional[str] = OMIT,
        archive_app_filter: typing.Optional[str] = OMIT,
        archive_value: typing.Optional[str] = OMIT,
        unarchive_value: typing.Optional[str] = OMIT,
        sort_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateCollectionResponse]:
        """
        Create a new collection in Directus.

        Parameters
        ----------
        collection : str
            Unique name of the collection.

        fields : typing.Sequence[typing.Dict[str, typing.Any]]
            The fields contained in this collection. See the fields reference for more information. Each individual field requires field, type, and interface to be provided.

        meta : typing.Optional[str]
            What metadata to return in the response.

        icon : typing.Optional[str]
            Name of a Google Material Design Icon that's assigned to this collection.

        note : typing.Optional[str]
            A note describing the collection.

        display_template : typing.Optional[str]
            Text representation of how items from this collection are shown across the system.

        hidden : typing.Optional[bool]
            Whether or not the collection is hidden from the navigation in the admin app.

        singleton : typing.Optional[bool]
            Whether or not the collection is treated as a single object.

        translation : typing.Optional[str]
            Key value pairs of how to show this collection's name in different languages in the admin app.

        versioning : typing.Optional[bool]
            Whether or not Content Versioning is enabled for this collection.

        archive_field : typing.Optional[str]
            What field holds the archive value.

        archive_app_filter : typing.Optional[str]
            What value to use for "archived" items.

        archive_value : typing.Optional[str]
            What value to use to "unarchive" items.

        unarchive_value : typing.Optional[str]
            Whether or not to show the "archived" filter.

        sort_field : typing.Optional[str]
            The sort field in the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "collections",
            method="POST",
            params={
                "meta": meta,
            },
            json={
                "collection": collection,
                "fields": fields,
                "icon": icon,
                "note": note,
                "display_template": display_template,
                "hidden": hidden,
                "singleton": singleton,
                "translation": translation,
                "versioning": versioning,
                "archive_field": archive_field,
                "archive_app_filter": archive_app_filter,
                "archive_value": archive_value,
                "unarchive_value": unarchive_value,
                "sort_field": sort_field,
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
                    CreateCollectionResponse,
                    parse_obj_as(
                        type_=CreateCollectionResponse,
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

    async def get_collection(
        self, id: str, *, meta: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetCollectionResponse]:
        """
        Retrieves the details of a single collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}",
            method="GET",
            params={
                "meta": meta,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionResponse,
                    parse_obj_as(
                        type_=GetCollectionResponse,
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

    async def delete_collection(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing collection. Warning: This will delete the whole collection, including the items within. Proceed with caution.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}",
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

    async def update_collection(
        self,
        id: str,
        *,
        meta: typing.Optional[str] = None,
        update_collection_request_meta: typing.Optional[UpdateCollectionRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateCollectionResponse]:
        """
        Update an existing collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        update_collection_request_meta : typing.Optional[UpdateCollectionRequestMeta]
            Metadata of the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}",
            method="PATCH",
            params={
                "meta": meta,
            },
            json={
                "meta": convert_and_respect_annotation_metadata(
                    object_=update_collection_request_meta, annotation=UpdateCollectionRequestMeta, direction="write"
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
                    UpdateCollectionResponse,
                    parse_obj_as(
                        type_=UpdateCollectionResponse,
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
