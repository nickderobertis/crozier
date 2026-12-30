

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param, jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.document import Document
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreFilesDocumentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_a_collection_of_documents(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        folder_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Document]]:
        """
        Get a collection of Documents given an employee or a folder

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Retrieves the list of documents by employee id

        folder_id : typing.Optional[int]
            Retrieves the list of documents by folder id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Document]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/core/documents",
            method="GET",
            params={
                "employee_id": employee_id,
                "folder_id": folder_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Document],
                    parse_obj_as(
                        type_=typing.List[Document],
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

    def create_a_document(
        self,
        *,
        filename: str,
        file: core.File,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        public: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.List[int]] = OMIT,
        is_pending_assignment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Document]:
        """
        Create a Document

        Parameters
        ----------
        filename : str

        file : core.File
            See core.File for more documentation

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        public : typing.Optional[bool]

        signees : typing.Optional[typing.List[int]]

        is_pending_assignment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Document]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/core/documents",
            method="POST",
            data={
                "employee_id": employee_id,
                "folder_id": folder_id,
                "request_esignature": request_esignature,
                "filename": filename,
                "public": public,
                "signees": jsonable_encoder(signees) if signees is not OMIT else OMIT,
                "is_pending_assignment": is_pending_assignment,
            },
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
                    Document,
                    parse_obj_as(
                        type_=Document,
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

    def get_a_document_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Document]:
        """
        Get a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Document]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/documents/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Document,
                    parse_obj_as(
                        type_=Document,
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

    def update_a_document_by_id(
        self,
        id: str,
        *,
        public: typing.Optional[bool] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Document]:
        """
        Update a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        public : typing.Optional[bool]

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        signees : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Document]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/documents/{encode_path_param(id)}",
            method="PUT",
            json={
                "public": public,
                "employee_id": employee_id,
                "folder_id": folder_id,
                "request_esignature": request_esignature,
                "signees": signees,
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
                    Document,
                    parse_obj_as(
                        type_=Document,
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

    def delete_a_document_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Document]:
        """
        Delete a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Document]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/documents/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Document,
                    parse_obj_as(
                        type_=Document,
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


class AsyncRawCoreFilesDocumentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_a_collection_of_documents(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        folder_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Document]]:
        """
        Get a collection of Documents given an employee or a folder

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Retrieves the list of documents by employee id

        folder_id : typing.Optional[int]
            Retrieves the list of documents by folder id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Document]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/core/documents",
            method="GET",
            params={
                "employee_id": employee_id,
                "folder_id": folder_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Document],
                    parse_obj_as(
                        type_=typing.List[Document],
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

    async def create_a_document(
        self,
        *,
        filename: str,
        file: core.File,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        public: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.List[int]] = OMIT,
        is_pending_assignment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Document]:
        """
        Create a Document

        Parameters
        ----------
        filename : str

        file : core.File
            See core.File for more documentation

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        public : typing.Optional[bool]

        signees : typing.Optional[typing.List[int]]

        is_pending_assignment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Document]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/core/documents",
            method="POST",
            data={
                "employee_id": employee_id,
                "folder_id": folder_id,
                "request_esignature": request_esignature,
                "filename": filename,
                "public": public,
                "signees": jsonable_encoder(signees) if signees is not OMIT else OMIT,
                "is_pending_assignment": is_pending_assignment,
            },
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
                    Document,
                    parse_obj_as(
                        type_=Document,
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

    async def get_a_document_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Document]:
        """
        Get a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Document]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/documents/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Document,
                    parse_obj_as(
                        type_=Document,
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

    async def update_a_document_by_id(
        self,
        id: str,
        *,
        public: typing.Optional[bool] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Document]:
        """
        Update a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        public : typing.Optional[bool]

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        signees : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Document]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/documents/{encode_path_param(id)}",
            method="PUT",
            json={
                "public": public,
                "employee_id": employee_id,
                "folder_id": folder_id,
                "request_esignature": request_esignature,
                "signees": signees,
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
                    Document,
                    parse_obj_as(
                        type_=Document,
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

    async def delete_a_document_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Document]:
        """
        Delete a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Document]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/documents/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Document,
                    parse_obj_as(
                        type_=Document,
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
