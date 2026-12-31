

import datetime as dt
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
from ..types.items_demo_collection_user_created import ItemsDemoCollectionUserCreated
from ..types.items_demo_collection_user_updated import ItemsDemoCollectionUserUpdated
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.create_items_demo_collection_request_body import CreateItemsDemoCollectionRequestBody
from .types.create_items_demo_collection_response import CreateItemsDemoCollectionResponse
from .types.create_items_directus_sync_id_map_request_body import CreateItemsDirectusSyncIdMapRequestBody
from .types.create_items_directus_sync_id_map_response import CreateItemsDirectusSyncIdMapResponse
from .types.delete_single_items_demo_collection_request_id import DeleteSingleItemsDemoCollectionRequestId
from .types.delete_single_items_directus_sync_id_map_request_id import DeleteSingleItemsDirectusSyncIdMapRequestId
from .types.read_items_demo_collection_response import ReadItemsDemoCollectionResponse
from .types.read_items_directus_sync_id_map_response import ReadItemsDirectusSyncIdMapResponse
from .types.read_single_items_demo_collection_request_id import ReadSingleItemsDemoCollectionRequestId
from .types.read_single_items_demo_collection_response import ReadSingleItemsDemoCollectionResponse
from .types.read_single_items_directus_sync_id_map_request_id import ReadSingleItemsDirectusSyncIdMapRequestId
from .types.read_single_items_directus_sync_id_map_response import ReadSingleItemsDirectusSyncIdMapResponse
from .types.update_items_demo_collection_request_body import UpdateItemsDemoCollectionRequestBody
from .types.update_items_demo_collection_response import UpdateItemsDemoCollectionResponse
from .types.update_items_directus_sync_id_map_request_body import UpdateItemsDirectusSyncIdMapRequestBody
from .types.update_items_directus_sync_id_map_response import UpdateItemsDirectusSyncIdMapResponse
from .types.update_single_items_demo_collection_request_id import UpdateSingleItemsDemoCollectionRequestId
from .types.update_single_items_demo_collection_response import UpdateSingleItemsDemoCollectionResponse
from .types.update_single_items_directus_sync_id_map_request_id import UpdateSingleItemsDirectusSyncIdMapRequestId
from .types.update_single_items_directus_sync_id_map_response import UpdateSingleItemsDirectusSyncIdMapResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawItemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_items_demo_collection(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReadItemsDemoCollectionResponse]:
        """
        List the demo_collection items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReadItemsDemoCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/demo_collection",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=ReadItemsDemoCollectionResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_items_demo_collection(
        self,
        *,
        request: CreateItemsDemoCollectionRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateItemsDemoCollectionResponse]:
        """
        Create a new demo_collection item.

        Parameters
        ----------
        request : CreateItemsDemoCollectionRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateItemsDemoCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/demo_collection",
            method="POST",
            params={
                "meta": meta,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateItemsDemoCollectionRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=CreateItemsDemoCollectionResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_items_demo_collection(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete multiple existing demo_collection items.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/demo_collection",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_items_demo_collection(
        self,
        *,
        request: UpdateItemsDemoCollectionRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateItemsDemoCollectionResponse]:
        """
        Update multiple demo_collection items at the same time.

        Parameters
        ----------
        request : UpdateItemsDemoCollectionRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateItemsDemoCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/demo_collection",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UpdateItemsDemoCollectionRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=UpdateItemsDemoCollectionResponse,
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

    def read_single_items_demo_collection(
        self,
        id: ReadSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReadSingleItemsDemoCollectionResponse]:
        """
        Retrieve a single demo_collection item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReadSingleItemsDemoCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/demo_collection/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadSingleItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=ReadSingleItemsDemoCollectionResponse,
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

    def delete_single_items_demo_collection(
        self, id: DeleteSingleItemsDemoCollectionRequestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an existing demo_collection item.

        Parameters
        ----------
        id : DeleteSingleItemsDemoCollectionRequestId
            Index of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/demo_collection/{encode_path_param(id)}",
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

    def update_single_items_demo_collection(
        self,
        id_: UpdateSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[str] = OMIT,
        user_created: typing.Optional[ItemsDemoCollectionUserCreated] = OMIT,
        date_created: typing.Optional[str] = OMIT,
        user_updated: typing.Optional[ItemsDemoCollectionUserUpdated] = OMIT,
        date_updated: typing.Optional[str] = OMIT,
        demo1: typing.Optional[str] = OMIT,
        demo2: typing.Optional[str] = OMIT,
        demo3: typing.Optional[str] = OMIT,
        demo4: typing.Optional[str] = OMIT,
        demo5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateSingleItemsDemoCollectionResponse]:
        """
        Update an existing demo_collection item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        status : typing.Optional[str]

        user_created : typing.Optional[ItemsDemoCollectionUserCreated]

        date_created : typing.Optional[str]

        user_updated : typing.Optional[ItemsDemoCollectionUserUpdated]

        date_updated : typing.Optional[str]

        demo1 : typing.Optional[str]

        demo2 : typing.Optional[str]

        demo3 : typing.Optional[str]

        demo4 : typing.Optional[str]

        demo5 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateSingleItemsDemoCollectionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/demo_collection/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "status": status,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=typing.Optional[ItemsDemoCollectionUserCreated], direction="write"
                ),
                "date_created": date_created,
                "user_updated": convert_and_respect_annotation_metadata(
                    object_=user_updated, annotation=typing.Optional[ItemsDemoCollectionUserUpdated], direction="write"
                ),
                "date_updated": date_updated,
                "demo_1": demo1,
                "demo_2": demo2,
                "demo_3": demo3,
                "demo_4": demo4,
                "demo_5": demo5,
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
                    UpdateSingleItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=UpdateSingleItemsDemoCollectionResponse,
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

    def read_items_directus_sync_id_map(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReadItemsDirectusSyncIdMapResponse]:
        """
        List the directus_sync_id_map items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReadItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=ReadItemsDirectusSyncIdMapResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_items_directus_sync_id_map(
        self,
        *,
        request: CreateItemsDirectusSyncIdMapRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateItemsDirectusSyncIdMapResponse]:
        """
        Create a new directus_sync_id_map item.

        Parameters
        ----------
        request : CreateItemsDirectusSyncIdMapRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
            method="POST",
            params={
                "meta": meta,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateItemsDirectusSyncIdMapRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=CreateItemsDirectusSyncIdMapResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_items_directus_sync_id_map(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete multiple existing directus_sync_id_map items.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_items_directus_sync_id_map(
        self,
        *,
        request: UpdateItemsDirectusSyncIdMapRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateItemsDirectusSyncIdMapResponse]:
        """
        Update multiple directus_sync_id_map items at the same time.

        Parameters
        ----------
        request : UpdateItemsDirectusSyncIdMapRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UpdateItemsDirectusSyncIdMapRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=UpdateItemsDirectusSyncIdMapResponse,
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

    def read_single_items_directus_sync_id_map(
        self,
        id: ReadSingleItemsDirectusSyncIdMapRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReadSingleItemsDirectusSyncIdMapResponse]:
        """
        Retrieve a single directus_sync_id_map item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReadSingleItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/directus_sync_id_map/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadSingleItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=ReadSingleItemsDirectusSyncIdMapResponse,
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

    def delete_single_items_directus_sync_id_map(
        self,
        id: DeleteSingleItemsDirectusSyncIdMapRequestId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete an existing directus_sync_id_map item.

        Parameters
        ----------
        id : DeleteSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/directus_sync_id_map/{encode_path_param(id)}",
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

    def update_single_items_directus_sync_id_map(
        self,
        id_: UpdateSingleItemsDirectusSyncIdMapRequestId,
        *,
        table: str,
        sync_id: str,
        local_id: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateSingleItemsDirectusSyncIdMapResponse]:
        """
        Update an existing directus_sync_id_map item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        table : str

        sync_id : str

        local_id : str

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        created_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateSingleItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/directus_sync_id_map/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "table": table,
                "sync_id": sync_id,
                "local_id": local_id,
                "created_at": created_at,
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
                    UpdateSingleItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=UpdateSingleItemsDirectusSyncIdMapResponse,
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


class AsyncRawItemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_items_demo_collection(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReadItemsDemoCollectionResponse]:
        """
        List the demo_collection items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReadItemsDemoCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/demo_collection",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=ReadItemsDemoCollectionResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_items_demo_collection(
        self,
        *,
        request: CreateItemsDemoCollectionRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateItemsDemoCollectionResponse]:
        """
        Create a new demo_collection item.

        Parameters
        ----------
        request : CreateItemsDemoCollectionRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateItemsDemoCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/demo_collection",
            method="POST",
            params={
                "meta": meta,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateItemsDemoCollectionRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=CreateItemsDemoCollectionResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_items_demo_collection(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete multiple existing demo_collection items.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/demo_collection",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_items_demo_collection(
        self,
        *,
        request: UpdateItemsDemoCollectionRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateItemsDemoCollectionResponse]:
        """
        Update multiple demo_collection items at the same time.

        Parameters
        ----------
        request : UpdateItemsDemoCollectionRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateItemsDemoCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/demo_collection",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UpdateItemsDemoCollectionRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=UpdateItemsDemoCollectionResponse,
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

    async def read_single_items_demo_collection(
        self,
        id: ReadSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReadSingleItemsDemoCollectionResponse]:
        """
        Retrieve a single demo_collection item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReadSingleItemsDemoCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/demo_collection/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadSingleItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=ReadSingleItemsDemoCollectionResponse,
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

    async def delete_single_items_demo_collection(
        self, id: DeleteSingleItemsDemoCollectionRequestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing demo_collection item.

        Parameters
        ----------
        id : DeleteSingleItemsDemoCollectionRequestId
            Index of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/demo_collection/{encode_path_param(id)}",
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

    async def update_single_items_demo_collection(
        self,
        id_: UpdateSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[str] = OMIT,
        user_created: typing.Optional[ItemsDemoCollectionUserCreated] = OMIT,
        date_created: typing.Optional[str] = OMIT,
        user_updated: typing.Optional[ItemsDemoCollectionUserUpdated] = OMIT,
        date_updated: typing.Optional[str] = OMIT,
        demo1: typing.Optional[str] = OMIT,
        demo2: typing.Optional[str] = OMIT,
        demo3: typing.Optional[str] = OMIT,
        demo4: typing.Optional[str] = OMIT,
        demo5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateSingleItemsDemoCollectionResponse]:
        """
        Update an existing demo_collection item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        status : typing.Optional[str]

        user_created : typing.Optional[ItemsDemoCollectionUserCreated]

        date_created : typing.Optional[str]

        user_updated : typing.Optional[ItemsDemoCollectionUserUpdated]

        date_updated : typing.Optional[str]

        demo1 : typing.Optional[str]

        demo2 : typing.Optional[str]

        demo3 : typing.Optional[str]

        demo4 : typing.Optional[str]

        demo5 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateSingleItemsDemoCollectionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/demo_collection/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "status": status,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=typing.Optional[ItemsDemoCollectionUserCreated], direction="write"
                ),
                "date_created": date_created,
                "user_updated": convert_and_respect_annotation_metadata(
                    object_=user_updated, annotation=typing.Optional[ItemsDemoCollectionUserUpdated], direction="write"
                ),
                "date_updated": date_updated,
                "demo_1": demo1,
                "demo_2": demo2,
                "demo_3": demo3,
                "demo_4": demo4,
                "demo_5": demo5,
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
                    UpdateSingleItemsDemoCollectionResponse,
                    parse_obj_as(
                        type_=UpdateSingleItemsDemoCollectionResponse,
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

    async def read_items_directus_sync_id_map(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReadItemsDirectusSyncIdMapResponse]:
        """
        List the directus_sync_id_map items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReadItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=ReadItemsDirectusSyncIdMapResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_items_directus_sync_id_map(
        self,
        *,
        request: CreateItemsDirectusSyncIdMapRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateItemsDirectusSyncIdMapResponse]:
        """
        Create a new directus_sync_id_map item.

        Parameters
        ----------
        request : CreateItemsDirectusSyncIdMapRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
            method="POST",
            params={
                "meta": meta,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=CreateItemsDirectusSyncIdMapRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=CreateItemsDirectusSyncIdMapResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_items_directus_sync_id_map(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete multiple existing directus_sync_id_map items.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_items_directus_sync_id_map(
        self,
        *,
        request: UpdateItemsDirectusSyncIdMapRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateItemsDirectusSyncIdMapResponse]:
        """
        Update multiple directus_sync_id_map items at the same time.

        Parameters
        ----------
        request : UpdateItemsDirectusSyncIdMapRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "items/directus_sync_id_map",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UpdateItemsDirectusSyncIdMapRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UpdateItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=UpdateItemsDirectusSyncIdMapResponse,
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

    async def read_single_items_directus_sync_id_map(
        self,
        id: ReadSingleItemsDirectusSyncIdMapRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReadSingleItemsDirectusSyncIdMapResponse]:
        """
        Retrieve a single directus_sync_id_map item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReadSingleItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/directus_sync_id_map/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReadSingleItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=ReadSingleItemsDirectusSyncIdMapResponse,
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

    async def delete_single_items_directus_sync_id_map(
        self,
        id: DeleteSingleItemsDirectusSyncIdMapRequestId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing directus_sync_id_map item.

        Parameters
        ----------
        id : DeleteSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/directus_sync_id_map/{encode_path_param(id)}",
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

    async def update_single_items_directus_sync_id_map(
        self,
        id_: UpdateSingleItemsDirectusSyncIdMapRequestId,
        *,
        table: str,
        sync_id: str,
        local_id: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateSingleItemsDirectusSyncIdMapResponse]:
        """
        Update an existing directus_sync_id_map item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        table : str

        sync_id : str

        local_id : str

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        created_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateSingleItemsDirectusSyncIdMapResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/directus_sync_id_map/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "table": table,
                "sync_id": sync_id,
                "local_id": local_id,
                "created_at": created_at,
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
                    UpdateSingleItemsDirectusSyncIdMapResponse,
                    parse_obj_as(
                        type_=UpdateSingleItemsDirectusSyncIdMapResponse,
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
