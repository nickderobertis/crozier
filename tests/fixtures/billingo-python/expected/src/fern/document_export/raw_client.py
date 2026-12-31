

import contextlib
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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.client_error_response import ClientErrorResponse
from ..types.document_export_filter_extra import DocumentExportFilterExtra
from ..types.document_export_id import DocumentExportId
from ..types.document_export_other_options import DocumentExportOtherOptions
from ..types.document_export_query_type import DocumentExportQueryType
from ..types.document_export_sort_by import DocumentExportSortBy
from ..types.document_export_status import DocumentExportStatus
from ..types.document_export_type import DocumentExportType
from ..types.payment_method import PaymentMethod
from ..types.server_error_response import ServerErrorResponse
from ..types.subscription_error_response import SubscriptionErrorResponse
from ..types.too_many_requests_response import TooManyRequestsResponse
from ..types.validation_error_response import ValidationErrorResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDocumentExportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create(
        self,
        *,
        query_type: DocumentExportQueryType,
        start_date: dt.date,
        end_date: dt.date,
        export_type: DocumentExportType,
        document_block_id: typing.Optional[int] = OMIT,
        number_start_year: typing.Optional[int] = OMIT,
        number_start_sequence: typing.Optional[int] = OMIT,
        number_end_year: typing.Optional[int] = OMIT,
        number_end_sequence: typing.Optional[int] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        sort_by: typing.Optional[DocumentExportSortBy] = OMIT,
        other_options: typing.Optional[DocumentExportOtherOptions] = OMIT,
        filter_extra: typing.Optional[DocumentExportFilterExtra] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DocumentExportId]:
        """
        Return with the id of the export.

        Parameters
        ----------
        query_type : DocumentExportQueryType

        start_date : dt.date

        end_date : dt.date

        export_type : DocumentExportType

        document_block_id : typing.Optional[int]

        number_start_year : typing.Optional[int]

        number_start_sequence : typing.Optional[int]

        number_end_year : typing.Optional[int]

        number_end_sequence : typing.Optional[int]

        payment_method : typing.Optional[PaymentMethod]

        sort_by : typing.Optional[DocumentExportSortBy]

        other_options : typing.Optional[DocumentExportOtherOptions]

        filter_extra : typing.Optional[DocumentExportFilterExtra]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DocumentExportId]
            Export job ID returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            "document-export",
            method="POST",
            json={
                "query_type": query_type,
                "start_date": start_date,
                "end_date": end_date,
                "document_block_id": document_block_id,
                "export_type": export_type,
                "number_start_year": number_start_year,
                "number_start_sequence": number_start_sequence,
                "number_end_year": number_end_year,
                "number_end_sequence": number_end_sequence,
                "payment_method": payment_method,
                "sort_by": sort_by,
                "other_options": other_options,
                "filter_extra": convert_and_respect_annotation_metadata(
                    object_=filter_extra, annotation=DocumentExportFilterExtra, direction="write"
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
                    DocumentExportId,
                    parse_obj_as(
                        type_=DocumentExportId,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    @contextlib.contextmanager
    def download(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Return the exported file.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Document export file.
        """
        with self._client_wrapper.httpx_client.stream(
            f"document-export/{encode_path_param(id)}/download",
            method="GET",
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ClientErrorResponse,
                                parse_obj_as(
                                    type_=ClientErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ClientErrorResponse,
                                parse_obj_as(
                                    type_=ClientErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 402:
                        raise PaymentRequiredError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                SubscriptionErrorResponse,
                                parse_obj_as(
                                    type_=SubscriptionErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ClientErrorResponse,
                                parse_obj_as(
                                    type_=ClientErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ValidationErrorResponse,
                                parse_obj_as(
                                    type_=ValidationErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 429:
                        raise TooManyRequestsError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                TooManyRequestsResponse,
                                parse_obj_as(
                                    type_=TooManyRequestsResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 500:
                        raise InternalServerError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ServerErrorResponse,
                                parse_obj_as(
                                    type_=ServerErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def poll(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DocumentExportStatus]:
        """
        Return state of the given export.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DocumentExportStatus]
            Export job status returned.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"document-export/{encode_path_param(id)}/poll",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DocumentExportStatus,
                    parse_obj_as(
                        type_=DocumentExportStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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


class AsyncRawDocumentExportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create(
        self,
        *,
        query_type: DocumentExportQueryType,
        start_date: dt.date,
        end_date: dt.date,
        export_type: DocumentExportType,
        document_block_id: typing.Optional[int] = OMIT,
        number_start_year: typing.Optional[int] = OMIT,
        number_start_sequence: typing.Optional[int] = OMIT,
        number_end_year: typing.Optional[int] = OMIT,
        number_end_sequence: typing.Optional[int] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        sort_by: typing.Optional[DocumentExportSortBy] = OMIT,
        other_options: typing.Optional[DocumentExportOtherOptions] = OMIT,
        filter_extra: typing.Optional[DocumentExportFilterExtra] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DocumentExportId]:
        """
        Return with the id of the export.

        Parameters
        ----------
        query_type : DocumentExportQueryType

        start_date : dt.date

        end_date : dt.date

        export_type : DocumentExportType

        document_block_id : typing.Optional[int]

        number_start_year : typing.Optional[int]

        number_start_sequence : typing.Optional[int]

        number_end_year : typing.Optional[int]

        number_end_sequence : typing.Optional[int]

        payment_method : typing.Optional[PaymentMethod]

        sort_by : typing.Optional[DocumentExportSortBy]

        other_options : typing.Optional[DocumentExportOtherOptions]

        filter_extra : typing.Optional[DocumentExportFilterExtra]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DocumentExportId]
            Export job ID returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "document-export",
            method="POST",
            json={
                "query_type": query_type,
                "start_date": start_date,
                "end_date": end_date,
                "document_block_id": document_block_id,
                "export_type": export_type,
                "number_start_year": number_start_year,
                "number_start_sequence": number_start_sequence,
                "number_end_year": number_end_year,
                "number_end_sequence": number_end_sequence,
                "payment_method": payment_method,
                "sort_by": sort_by,
                "other_options": other_options,
                "filter_extra": convert_and_respect_annotation_metadata(
                    object_=filter_extra, annotation=DocumentExportFilterExtra, direction="write"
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
                    DocumentExportId,
                    parse_obj_as(
                        type_=DocumentExportId,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    @contextlib.asynccontextmanager
    async def download(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Return the exported file.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Document export file.
        """
        async with self._client_wrapper.httpx_client.stream(
            f"document-export/{encode_path_param(id)}/download",
            method="GET",
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 400:
                        raise BadRequestError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ClientErrorResponse,
                                parse_obj_as(
                                    type_=ClientErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ClientErrorResponse,
                                parse_obj_as(
                                    type_=ClientErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 402:
                        raise PaymentRequiredError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                SubscriptionErrorResponse,
                                parse_obj_as(
                                    type_=SubscriptionErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ClientErrorResponse,
                                parse_obj_as(
                                    type_=ClientErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ValidationErrorResponse,
                                parse_obj_as(
                                    type_=ValidationErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 429:
                        raise TooManyRequestsError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                TooManyRequestsResponse,
                                parse_obj_as(
                                    type_=TooManyRequestsResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 500:
                        raise InternalServerError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ServerErrorResponse,
                                parse_obj_as(
                                    type_=ServerErrorResponse,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def poll(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DocumentExportStatus]:
        """
        Return state of the given export.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DocumentExportStatus]
            Export job status returned.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"document-export/{encode_path_param(id)}/poll",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DocumentExportStatus,
                    parse_obj_as(
                        type_=DocumentExportStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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
