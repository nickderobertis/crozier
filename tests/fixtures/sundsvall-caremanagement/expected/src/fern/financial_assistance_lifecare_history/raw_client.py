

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
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.lifecare_calculation import LifecareCalculation
from ..types.lifecare_decision import LifecareDecision
from ..types.lifecare_document import LifecareDocument
from ..types.problem import Problem
from pydantic import ValidationError


class RawFinancialAssistanceLifecareHistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_documents(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LifecareDocument]]:
        """
        The applicant's Lifecare documents over the period — metadata only (id, title, date, type, owner). Fetch a single document's content via the /documents/{documentId}/content endpoint. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LifecareDocument]]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/documents",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LifecareDocument],
                    parse_obj_as(
                        type_=typing.List[LifecareDocument],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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
    def read_document_content(
        self,
        municipality_id: str,
        namespace: str,
        document_id: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Streams a single Lifecare document's content (the generated PDF) straight from Lifecare. caremanagement only forwards the bytes. The document must belong to the given applicant (partyId) — a document id not in that applicant's list for the period yields 404, so a caller cannot read another applicant's document by its Lifecare id. 502 when Lifecare is unreachable; Lifecare answers 404 when the document has no generated PDF (content exists only for PDF-backed document types).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        document_id : str
            The Lifecare document id

        party_id : str
            The applicant's partyId (personId GUID) that owns the document

        from_ : typing.Optional[dt.date]
            Inclusive start of the ownership-check period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the ownership-check period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Successful Operation
        """
        with self._client_wrapper.httpx_client.stream(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/documents/{encode_path_param(document_id)}/content",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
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
                                BadRequestErrorBody,
                                parse_obj_as(
                                    type_=BadRequestErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 500:
                        raise InternalServerError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Problem,
                                parse_obj_as(
                                    type_=Problem,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 502:
                        raise BadGatewayError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Problem,
                                parse_obj_as(
                                    type_=Problem,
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

    def list_decisions(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LifecareDecision]]:
        """
        The applicant's Lifecare decisions over the period — the decision header plus the persons each concerned — served straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LifecareDecision]]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/decisions",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LifecareDecision],
                    parse_obj_as(
                        type_=typing.List[LifecareDecision],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def list_calculations(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LifecareCalculation]]:
        """
        The applicant's Lifecare calculations over the period — the full breakdown (header sums plus income, expense, special-expense and household-member rows) the frontend renders straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LifecareCalculation]]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculations",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LifecareCalculation],
                    parse_obj_as(
                        type_=typing.List[LifecareCalculation],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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


class AsyncRawFinancialAssistanceLifecareHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_documents(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LifecareDocument]]:
        """
        The applicant's Lifecare documents over the period — metadata only (id, title, date, type, owner). Fetch a single document's content via the /documents/{documentId}/content endpoint. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LifecareDocument]]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/documents",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LifecareDocument],
                    parse_obj_as(
                        type_=typing.List[LifecareDocument],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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
    async def read_document_content(
        self,
        municipality_id: str,
        namespace: str,
        document_id: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Streams a single Lifecare document's content (the generated PDF) straight from Lifecare. caremanagement only forwards the bytes. The document must belong to the given applicant (partyId) — a document id not in that applicant's list for the period yields 404, so a caller cannot read another applicant's document by its Lifecare id. 502 when Lifecare is unreachable; Lifecare answers 404 when the document has no generated PDF (content exists only for PDF-backed document types).

        Parameters
        ----------
        municipality_id : str

        namespace : str

        document_id : str
            The Lifecare document id

        party_id : str
            The applicant's partyId (personId GUID) that owns the document

        from_ : typing.Optional[dt.date]
            Inclusive start of the ownership-check period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the ownership-check period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Successful Operation
        """
        async with self._client_wrapper.httpx_client.stream(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/documents/{encode_path_param(document_id)}/content",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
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
                                BadRequestErrorBody,
                                parse_obj_as(
                                    type_=BadRequestErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 500:
                        raise InternalServerError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Problem,
                                parse_obj_as(
                                    type_=Problem,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 502:
                        raise BadGatewayError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                Problem,
                                parse_obj_as(
                                    type_=Problem,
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

    async def list_decisions(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LifecareDecision]]:
        """
        The applicant's Lifecare decisions over the period — the decision header plus the persons each concerned — served straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LifecareDecision]]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/decisions",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LifecareDecision],
                    parse_obj_as(
                        type_=typing.List[LifecareDecision],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def list_calculations(
        self,
        municipality_id: str,
        namespace: str,
        *,
        party_id: str,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LifecareCalculation]]:
        """
        The applicant's Lifecare calculations over the period — the full breakdown (header sums plus income, expense, special-expense and household-member rows) the frontend renders straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        party_id : str
            The applicant's partyId (personId GUID)

        from_ : typing.Optional[dt.date]
            Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.

        to : typing.Optional[dt.date]
            Inclusive end of the listing period (ISO date). Defaults to today.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LifecareCalculation]]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/financial-assistance/calculations",
            method="GET",
            params={
                "partyId": party_id,
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LifecareCalculation],
                    parse_obj_as(
                        type_=typing.List[LifecareCalculation],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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
