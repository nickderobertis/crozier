

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from .types.delete_collections_collection_id_documents_document_id_response import (
    DeleteCollectionsCollectionIdDocumentsDocumentIdResponse,
)
from .types.get_collections_id_documents_response import GetCollectionsIdDocumentsResponse
from .types.post_collections_id_documents_create_text_request_type import (
    PostCollectionsIdDocumentsCreateTextRequestType,
)
from .types.post_collections_id_documents_create_text_response import PostCollectionsIdDocumentsCreateTextResponse
from .types.post_upload_collection_id_response import PostUploadCollectionIdResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDocumentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_documents_in_collection(
        self,
        id: int,
        *,
        type: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCollectionsIdDocumentsResponse]:
        """
        Parameters
        ----------
        id : int

        type : typing.Optional[str]
            Filter by document type

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCollectionsIdDocumentsResponse]
            List of documents with pagination
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/documents",
            method="GET",
            params={
                "type": type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionsIdDocumentsResponse,
                    parse_obj_as(
                        type_=GetCollectionsIdDocumentsResponse,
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

    def create_a_text_document_in_collection(
        self,
        id: int,
        *,
        title: str,
        content: str,
        type: typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostCollectionsIdDocumentsCreateTextResponse]:
        """
        Parameters
        ----------
        id : int

        title : str

        content : str

        type : typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostCollectionsIdDocumentsCreateTextResponse]
            Text document created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/documents/create-text",
            method="POST",
            json={
                "title": title,
                "content": content,
                "type": type,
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
                    PostCollectionsIdDocumentsCreateTextResponse,
                    parse_obj_as(
                        type_=PostCollectionsIdDocumentsCreateTextResponse,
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

    def upload_file_to_collection_primary_endpoint(
        self, collection_id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostUploadCollectionIdResponse]:
        """
        Primary file upload endpoint with real-time processing feedback

        Parameters
        ----------
        collection_id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostUploadCollectionIdResponse]
            File uploaded and processed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"upload/{encode_path_param(collection_id)}",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostUploadCollectionIdResponse,
                    parse_obj_as(
                        type_=PostUploadCollectionIdResponse,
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

    def upload_file_to_collection_alternative_endpoint(
        self, id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Alternative file upload endpoint - should work the same as /upload/{collectionId}

        Parameters
        ----------
        id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/documents/upload",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def delete_document_from_collection(
        self, collection_id: int, document_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteCollectionsCollectionIdDocumentsDocumentIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        document_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteCollectionsCollectionIdDocumentsDocumentIdResponse]
            Document deleted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(collection_id)}/documents/{encode_path_param(document_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteCollectionsCollectionIdDocumentsDocumentIdResponse,
                    parse_obj_as(
                        type_=DeleteCollectionsCollectionIdDocumentsDocumentIdResponse,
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


class AsyncRawDocumentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_documents_in_collection(
        self,
        id: int,
        *,
        type: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCollectionsIdDocumentsResponse]:
        """
        Parameters
        ----------
        id : int

        type : typing.Optional[str]
            Filter by document type

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCollectionsIdDocumentsResponse]
            List of documents with pagination
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/documents",
            method="GET",
            params={
                "type": type,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionsIdDocumentsResponse,
                    parse_obj_as(
                        type_=GetCollectionsIdDocumentsResponse,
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

    async def create_a_text_document_in_collection(
        self,
        id: int,
        *,
        title: str,
        content: str,
        type: typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostCollectionsIdDocumentsCreateTextResponse]:
        """
        Parameters
        ----------
        id : int

        title : str

        content : str

        type : typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostCollectionsIdDocumentsCreateTextResponse]
            Text document created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/documents/create-text",
            method="POST",
            json={
                "title": title,
                "content": content,
                "type": type,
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
                    PostCollectionsIdDocumentsCreateTextResponse,
                    parse_obj_as(
                        type_=PostCollectionsIdDocumentsCreateTextResponse,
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

    async def upload_file_to_collection_primary_endpoint(
        self, collection_id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostUploadCollectionIdResponse]:
        """
        Primary file upload endpoint with real-time processing feedback

        Parameters
        ----------
        collection_id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostUploadCollectionIdResponse]
            File uploaded and processed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"upload/{encode_path_param(collection_id)}",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostUploadCollectionIdResponse,
                    parse_obj_as(
                        type_=PostUploadCollectionIdResponse,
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

    async def upload_file_to_collection_alternative_endpoint(
        self, id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Alternative file upload endpoint - should work the same as /upload/{collectionId}

        Parameters
        ----------
        id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/documents/upload",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def delete_document_from_collection(
        self, collection_id: int, document_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteCollectionsCollectionIdDocumentsDocumentIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        document_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteCollectionsCollectionIdDocumentsDocumentIdResponse]
            Document deleted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(collection_id)}/documents/{encode_path_param(document_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteCollectionsCollectionIdDocumentsDocumentIdResponse,
                    parse_obj_as(
                        type_=DeleteCollectionsCollectionIdDocumentsDocumentIdResponse,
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
