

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
from ..types.chunking_strategy_request_param import ChunkingStrategyRequestParam
from ..types.delete_vector_store_file_response import DeleteVectorStoreFileResponse
from ..types.delete_vector_store_response import DeleteVectorStoreResponse
from ..types.list_vector_store_files_response import ListVectorStoreFilesResponse
from ..types.list_vector_stores_response import ListVectorStoresResponse
from ..types.metadata import Metadata
from ..types.vector_store_expiration_after import VectorStoreExpirationAfter
from ..types.vector_store_file_batch_object import VectorStoreFileBatchObject
from ..types.vector_store_file_object import VectorStoreFileObject
from ..types.vector_store_object import VectorStoreObject
from .types.create_vector_store_request_chunking_strategy import CreateVectorStoreRequestChunkingStrategy
from .types.list_files_in_vector_store_batch_request_filter import ListFilesInVectorStoreBatchRequestFilter
from .types.list_files_in_vector_store_batch_request_order import ListFilesInVectorStoreBatchRequestOrder
from .types.list_vector_store_files_request_filter import ListVectorStoreFilesRequestFilter
from .types.list_vector_store_files_request_order import ListVectorStoreFilesRequestOrder
from .types.list_vector_stores_request_order import ListVectorStoresRequestOrder
from .types.update_vector_store_request_expires_after import UpdateVectorStoreRequestExpiresAfter
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawVectorStoresClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_vector_stores(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoresRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListVectorStoresResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoresRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListVectorStoresResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "vector_stores",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListVectorStoresResponse,
                    parse_obj_as(
                        type_=ListVectorStoresResponse,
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

    def create_vector_store(
        self,
        *,
        file_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[VectorStoreExpirationAfter] = OMIT,
        chunking_strategy: typing.Optional[CreateVectorStoreRequestChunkingStrategy] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VectorStoreObject]:
        """
        Parameters
        ----------
        file_ids : typing.Optional[typing.Sequence[str]]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[VectorStoreExpirationAfter]

        chunking_strategy : typing.Optional[CreateVectorStoreRequestChunkingStrategy]
            The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy. Only applicable if `file_ids` is non-empty.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "vector_stores",
            method="POST",
            json={
                "file_ids": file_ids,
                "name": name,
                "expires_after": convert_and_respect_annotation_metadata(
                    object_=expires_after, annotation=VectorStoreExpirationAfter, direction="write"
                ),
                "chunking_strategy": convert_and_respect_annotation_metadata(
                    object_=chunking_strategy, annotation=CreateVectorStoreRequestChunkingStrategy, direction="write"
                ),
                "metadata": metadata,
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
                    VectorStoreObject,
                    parse_obj_as(
                        type_=VectorStoreObject,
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

    def get_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VectorStoreObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreObject,
                    parse_obj_as(
                        type_=VectorStoreObject,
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

    def modify_vector_store(
        self,
        vector_store_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[UpdateVectorStoreRequestExpiresAfter] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VectorStoreObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to modify.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[UpdateVectorStoreRequestExpiresAfter]
            The expiration policy for a vector store.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}",
            method="POST",
            json={
                "name": name,
                "expires_after": convert_and_respect_annotation_metadata(
                    object_=expires_after,
                    annotation=typing.Optional[UpdateVectorStoreRequestExpiresAfter],
                    direction="write",
                ),
                "metadata": metadata,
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
                    VectorStoreObject,
                    parse_obj_as(
                        type_=VectorStoreObject,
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

    def delete_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteVectorStoreResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteVectorStoreResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteVectorStoreResponse,
                    parse_obj_as(
                        type_=DeleteVectorStoreResponse,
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

    def create_vector_store_file_batch(
        self,
        vector_store_id: str,
        *,
        file_ids: typing.Sequence[str],
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VectorStoreFileBatchObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File Batch.

        file_ids : typing.Sequence[str]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreFileBatchObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches",
            method="POST",
            json={
                "file_ids": file_ids,
                "chunking_strategy": convert_and_respect_annotation_metadata(
                    object_=chunking_strategy, annotation=ChunkingStrategyRequestParam, direction="write"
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
                    VectorStoreFileBatchObject,
                    parse_obj_as(
                        type_=VectorStoreFileBatchObject,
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

    def get_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VectorStoreFileBatchObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreFileBatchObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches/{encode_path_param(batch_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreFileBatchObject,
                    parse_obj_as(
                        type_=VectorStoreFileBatchObject,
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

    def cancel_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VectorStoreFileBatchObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreFileBatchObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches/{encode_path_param(batch_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreFileBatchObject,
                    parse_obj_as(
                        type_=VectorStoreFileBatchObject,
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

    def list_files_in_vector_store_batch(
        self,
        vector_store_id: str,
        batch_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListFilesInVectorStoreBatchRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListFilesInVectorStoreBatchRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListVectorStoreFilesResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        batch_id : str
            The ID of the file batch that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListFilesInVectorStoreBatchRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListFilesInVectorStoreBatchRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListVectorStoreFilesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches/{encode_path_param(batch_id)}/files",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListVectorStoreFilesResponse,
                    parse_obj_as(
                        type_=ListVectorStoreFilesResponse,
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

    def list_vector_store_files(
        self,
        vector_store_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoreFilesRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListVectorStoreFilesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListVectorStoreFilesResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoreFilesRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListVectorStoreFilesRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListVectorStoreFilesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListVectorStoreFilesResponse,
                    parse_obj_as(
                        type_=ListVectorStoreFilesResponse,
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

    def create_vector_store_file(
        self,
        vector_store_id: str,
        *,
        file_id: str,
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VectorStoreFileObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File.

        file_id : str
            A [File](/docs/api-reference/files) ID that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreFileObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files",
            method="POST",
            json={
                "file_id": file_id,
                "chunking_strategy": convert_and_respect_annotation_metadata(
                    object_=chunking_strategy, annotation=ChunkingStrategyRequestParam, direction="write"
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
                    VectorStoreFileObject,
                    parse_obj_as(
                        type_=VectorStoreFileObject,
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

    def get_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VectorStoreFileObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VectorStoreFileObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files/{encode_path_param(file_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreFileObject,
                    parse_obj_as(
                        type_=VectorStoreFileObject,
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

    def delete_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteVectorStoreFileResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteVectorStoreFileResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files/{encode_path_param(file_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteVectorStoreFileResponse,
                    parse_obj_as(
                        type_=DeleteVectorStoreFileResponse,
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


class AsyncRawVectorStoresClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_vector_stores(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoresRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListVectorStoresResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoresRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListVectorStoresResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vector_stores",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListVectorStoresResponse,
                    parse_obj_as(
                        type_=ListVectorStoresResponse,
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

    async def create_vector_store(
        self,
        *,
        file_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[VectorStoreExpirationAfter] = OMIT,
        chunking_strategy: typing.Optional[CreateVectorStoreRequestChunkingStrategy] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VectorStoreObject]:
        """
        Parameters
        ----------
        file_ids : typing.Optional[typing.Sequence[str]]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[VectorStoreExpirationAfter]

        chunking_strategy : typing.Optional[CreateVectorStoreRequestChunkingStrategy]
            The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy. Only applicable if `file_ids` is non-empty.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "vector_stores",
            method="POST",
            json={
                "file_ids": file_ids,
                "name": name,
                "expires_after": convert_and_respect_annotation_metadata(
                    object_=expires_after, annotation=VectorStoreExpirationAfter, direction="write"
                ),
                "chunking_strategy": convert_and_respect_annotation_metadata(
                    object_=chunking_strategy, annotation=CreateVectorStoreRequestChunkingStrategy, direction="write"
                ),
                "metadata": metadata,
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
                    VectorStoreObject,
                    parse_obj_as(
                        type_=VectorStoreObject,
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

    async def get_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VectorStoreObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreObject,
                    parse_obj_as(
                        type_=VectorStoreObject,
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

    async def modify_vector_store(
        self,
        vector_store_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        expires_after: typing.Optional[UpdateVectorStoreRequestExpiresAfter] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VectorStoreObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to modify.

        name : typing.Optional[str]
            The name of the vector store.

        expires_after : typing.Optional[UpdateVectorStoreRequestExpiresAfter]
            The expiration policy for a vector store.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}",
            method="POST",
            json={
                "name": name,
                "expires_after": convert_and_respect_annotation_metadata(
                    object_=expires_after,
                    annotation=typing.Optional[UpdateVectorStoreRequestExpiresAfter],
                    direction="write",
                ),
                "metadata": metadata,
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
                    VectorStoreObject,
                    parse_obj_as(
                        type_=VectorStoreObject,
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

    async def delete_vector_store(
        self, vector_store_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteVectorStoreResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteVectorStoreResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteVectorStoreResponse,
                    parse_obj_as(
                        type_=DeleteVectorStoreResponse,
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

    async def create_vector_store_file_batch(
        self,
        vector_store_id: str,
        *,
        file_ids: typing.Sequence[str],
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VectorStoreFileBatchObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File Batch.

        file_ids : typing.Sequence[str]
            A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreFileBatchObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches",
            method="POST",
            json={
                "file_ids": file_ids,
                "chunking_strategy": convert_and_respect_annotation_metadata(
                    object_=chunking_strategy, annotation=ChunkingStrategyRequestParam, direction="write"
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
                    VectorStoreFileBatchObject,
                    parse_obj_as(
                        type_=VectorStoreFileBatchObject,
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

    async def get_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VectorStoreFileBatchObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreFileBatchObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches/{encode_path_param(batch_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreFileBatchObject,
                    parse_obj_as(
                        type_=VectorStoreFileBatchObject,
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

    async def cancel_vector_store_file_batch(
        self, vector_store_id: str, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VectorStoreFileBatchObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file batch belongs to.

        batch_id : str
            The ID of the file batch to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreFileBatchObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches/{encode_path_param(batch_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreFileBatchObject,
                    parse_obj_as(
                        type_=VectorStoreFileBatchObject,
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

    async def list_files_in_vector_store_batch(
        self,
        vector_store_id: str,
        batch_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListFilesInVectorStoreBatchRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListFilesInVectorStoreBatchRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListVectorStoreFilesResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        batch_id : str
            The ID of the file batch that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListFilesInVectorStoreBatchRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListFilesInVectorStoreBatchRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListVectorStoreFilesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/file_batches/{encode_path_param(batch_id)}/files",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListVectorStoreFilesResponse,
                    parse_obj_as(
                        type_=ListVectorStoreFilesResponse,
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

    async def list_vector_store_files(
        self,
        vector_store_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListVectorStoreFilesRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        filter: typing.Optional[ListVectorStoreFilesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListVectorStoreFilesResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the files belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListVectorStoreFilesRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        filter : typing.Optional[ListVectorStoreFilesRequestFilter]
            Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListVectorStoreFilesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListVectorStoreFilesResponse,
                    parse_obj_as(
                        type_=ListVectorStoreFilesResponse,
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

    async def create_vector_store_file(
        self,
        vector_store_id: str,
        *,
        file_id: str,
        chunking_strategy: typing.Optional[ChunkingStrategyRequestParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VectorStoreFileObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store for which to create a File.

        file_id : str
            A [File](/docs/api-reference/files) ID that the vector store should use. Useful for tools like `file_search` that can access files.

        chunking_strategy : typing.Optional[ChunkingStrategyRequestParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreFileObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files",
            method="POST",
            json={
                "file_id": file_id,
                "chunking_strategy": convert_and_respect_annotation_metadata(
                    object_=chunking_strategy, annotation=ChunkingStrategyRequestParam, direction="write"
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
                    VectorStoreFileObject,
                    parse_obj_as(
                        type_=VectorStoreFileObject,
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

    async def get_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VectorStoreFileObject]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file being retrieved.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VectorStoreFileObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files/{encode_path_param(file_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VectorStoreFileObject,
                    parse_obj_as(
                        type_=VectorStoreFileObject,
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

    async def delete_vector_store_file(
        self, vector_store_id: str, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteVectorStoreFileResponse]:
        """
        Parameters
        ----------
        vector_store_id : str
            The ID of the vector store that the file belongs to.

        file_id : str
            The ID of the file to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteVectorStoreFileResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"vector_stores/{encode_path_param(vector_store_id)}/files/{encode_path_param(file_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteVectorStoreFileResponse,
                    parse_obj_as(
                        type_=DeleteVectorStoreFileResponse,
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
