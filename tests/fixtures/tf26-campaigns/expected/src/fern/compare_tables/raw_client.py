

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.page_context import PageContext
from ..types.table_detail_out import TableDetailOut
from ..types.table_list_out import TableListOut
from ..types.table_overview_started import TableOverviewStarted
from ..types.table_overview_state import TableOverviewState
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCompareTablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_tables(
        self, *, category: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TableListOut]:
        """
        Every table in one category, for the browse-by-subcategory picker.

        Parameters
        ----------
        category : str
            'ürün' or 'kampanya'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TableListOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare-tables",
            method="GET",
            params={
                "category": category,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableListOut,
                    parse_obj_as(
                        type_=TableListOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def get_table(
        self, table_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TableDetailOut]:
        """
        One table, shaped for `<ProducedTable />`.

        Column order is: a `Banka` column first (bank keys the frontend already
        knows how to render), then every column the table itself declared in the
        order the producer chose, then the two derived validity columns.

        The validity pair is split rather than shown as one range string because the
        two halves are read differently: the verdict is a `badge`, which
        `resolveTable` makes filterable, and the end date is a `date`, which it makes
        sortable. One combined column would be neither — and filtering by whether an
        offer is still live, and sorting by when it ends, are the two things this
        data is for.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TableDetailOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/compare-tables/{encode_path_param(table_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableDetailOut,
                    parse_obj_as(
                        type_=TableDetailOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def get_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TableOverviewState]:
        """
        The overview, or what is happening instead.

        Deliberately not "generate one if it is missing". Writing an overview needs
        the page as the browser sees it — an outline and a screenshot this endpoint
        has no way to produce — so the client asks here first and only pays for a
        capture when the answer is `missing`. A GET that quietly cost a
        vision-model call would also be a GET that is not safe to retry.

        `generating` is the reason this returns a wrapper instead of a 404. A model
        reading a screenshot takes a minute on a quiet host and several on a busy
        one, and a client that cannot tell "still working" from "nothing here" has
        to guess a timeout — which is either too short for the busy host or leaves
        a card spinning at a dead one.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TableOverviewState]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/compare-tables/{encode_path_param(table_id)}/overview",
            method="GET",
            params={
                "locale": locale,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableOverviewState,
                    parse_obj_as(
                        type_=TableOverviewState,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def create_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TableOverviewStarted]:
        """
        Start writing the overview for one table. Poll the GET for the result.

        **Accepted, not written.** A generation takes 70-120 seconds, which is
        longer than the things between this and the browser are willing to hold a
        socket open -- the dev server's `/api` proxy cuts it at 30. So the work
        starts in a thread and the client polls the GET it already calls on
        arrival, which is the same row every later visitor will read.

        The table the agent reads is `get_table`'s own output, not the payload the
        caller sent: the browser supplies what it *saw* -- the outline and the
        screenshot -- and the figures come from the same function that rendered
        them, so nothing on the wire can talk the agent into summarising a table
        the server does not have.

        No authentication, like the rest of this router: the pool is public data.
        The cost of that is bounded by the cache, which answers every repeat for
        free, and by the single-flight lock, which collapses a stampede on one
        table into one call. If it ever needs a gate, it needs a rate limit rather
        than a login.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TableOverviewStarted]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/compare-tables/{encode_path_param(table_id)}/overview",
            method="POST",
            json={
                "locale": locale,
                "page": convert_and_respect_annotation_metadata(
                    object_=page, annotation=PageContext, direction="write"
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
                    TableOverviewStarted,
                    parse_obj_as(
                        type_=TableOverviewStarted,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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


class AsyncRawCompareTablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_tables(
        self, *, category: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TableListOut]:
        """
        Every table in one category, for the browse-by-subcategory picker.

        Parameters
        ----------
        category : str
            'ürün' or 'kampanya'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TableListOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare-tables",
            method="GET",
            params={
                "category": category,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableListOut,
                    parse_obj_as(
                        type_=TableListOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def get_table(
        self, table_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TableDetailOut]:
        """
        One table, shaped for `<ProducedTable />`.

        Column order is: a `Banka` column first (bank keys the frontend already
        knows how to render), then every column the table itself declared in the
        order the producer chose, then the two derived validity columns.

        The validity pair is split rather than shown as one range string because the
        two halves are read differently: the verdict is a `badge`, which
        `resolveTable` makes filterable, and the end date is a `date`, which it makes
        sortable. One combined column would be neither — and filtering by whether an
        offer is still live, and sorting by when it ends, are the two things this
        data is for.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TableDetailOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/compare-tables/{encode_path_param(table_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableDetailOut,
                    parse_obj_as(
                        type_=TableDetailOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def get_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TableOverviewState]:
        """
        The overview, or what is happening instead.

        Deliberately not "generate one if it is missing". Writing an overview needs
        the page as the browser sees it — an outline and a screenshot this endpoint
        has no way to produce — so the client asks here first and only pays for a
        capture when the answer is `missing`. A GET that quietly cost a
        vision-model call would also be a GET that is not safe to retry.

        `generating` is the reason this returns a wrapper instead of a 404. A model
        reading a screenshot takes a minute on a quiet host and several on a busy
        one, and a client that cannot tell "still working" from "nothing here" has
        to guess a timeout — which is either too short for the busy host or leaves
        a card spinning at a dead one.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TableOverviewState]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/compare-tables/{encode_path_param(table_id)}/overview",
            method="GET",
            params={
                "locale": locale,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TableOverviewState,
                    parse_obj_as(
                        type_=TableOverviewState,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def create_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TableOverviewStarted]:
        """
        Start writing the overview for one table. Poll the GET for the result.

        **Accepted, not written.** A generation takes 70-120 seconds, which is
        longer than the things between this and the browser are willing to hold a
        socket open -- the dev server's `/api` proxy cuts it at 30. So the work
        starts in a thread and the client polls the GET it already calls on
        arrival, which is the same row every later visitor will read.

        The table the agent reads is `get_table`'s own output, not the payload the
        caller sent: the browser supplies what it *saw* -- the outline and the
        screenshot -- and the figures come from the same function that rendered
        them, so nothing on the wire can talk the agent into summarising a table
        the server does not have.

        No authentication, like the rest of this router: the pool is public data.
        The cost of that is bounded by the cache, which answers every repeat for
        free, and by the single-flight lock, which collapses a stampede on one
        table into one call. If it ever needs a gate, it needs a rate limit rather
        than a login.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TableOverviewStarted]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/compare-tables/{encode_path_param(table_id)}/overview",
            method="POST",
            json={
                "locale": locale,
                "page": convert_and_respect_annotation_metadata(
                    object_=page, annotation=PageContext, direction="write"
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
                    TableOverviewStarted,
                    parse_obj_as(
                        type_=TableOverviewStarted,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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
