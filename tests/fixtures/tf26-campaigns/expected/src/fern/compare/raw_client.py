

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.comparison_out import ComparisonOut
from ..types.constraints_out import ConstraintsOut
from ..types.live_overview_state import LiveOverviewState
from ..types.page_context import PageContext
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCompareClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def finance(
        self,
        *,
        family: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ComparisonOut]:
        """
        One financing product at every bank that sells it.

        Payment schedules are omitted -- ten full schedules would be megabytes of
        rows nobody reads in a ranking. Fetch one from /api/banks/{bank}/finance.

        Parameters
        ----------
        family : str
            A family key from /api/banks/families.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]
            Optional customer-supplied monthly profit-rate scenario, as a percentage.

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ComparisonOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare/finance",
            method="GET",
            params={
                "family": family,
                "amount": amount,
                "term": term,
                "monthly_profit_rate": monthly_profit_rate,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    def profit_share(
        self,
        *,
        amount: float,
        term: int,
        family: typing.Optional[str] = None,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ComparisonOut]:
        """
        One participation account at every bank that sells it.

        Parameters
        ----------
        amount : float

        term : int

        family : typing.Optional[str]

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ComparisonOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare/profit-share",
            method="GET",
            params={
                "family": family,
                "amount": amount,
                "term": term,
                "unit": unit,
                "currency": currency,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    def exchange(
        self,
        *,
        source: str,
        target: str,
        amount: float,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ComparisonOut]:
        """
        The same conversion at every bank that converts.

        Each result carries `derived`. False means the bank converted it itself;
        True means we multiplied the bank's own quoted rate, which is the single
        agreed exception to "never compute a number ourselves". The UI must label
        a derived figure -- it is our arithmetic, not the bank's answer.

        Parameters
        ----------
        source : str

        target : str

        amount : float

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ComparisonOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare/exchange",
            method="GET",
            params={
                "source": source,
                "target": target,
                "amount": amount,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    def card(
        self,
        *,
        amount: float,
        installments: int,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ComparisonOut]:
        """
        Every card at every bank that publishes a card calculator, ranked.

        Cards have no cross-bank family: each bank sells its own catalogue under
        its own names, so this quotes every card every in-scope bank publishes
        rather than one named product. A bank that states only a rate and no
        instalment sinks to the bottom of the ranking rather than winning it.

        Parameters
        ----------
        amount : float

        installments : int

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ComparisonOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare/card",
            method="GET",
            params={
                "amount": amount,
                "installments": installments,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    def constraints(
        self,
        *,
        family: str,
        category: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ConstraintsOut]:
        """
        What the selected banks will accept, before anyone is asked.

        Read from the catalogues, which the provider layer caches, so a form can
        call this on every change without touching a bank endpoint each time.

        The value is `intersection`: Dünya's konut product stops at 84 months while
        the other five reach 120, so a run including Dünya can only ask for 84.
        Showing that as a ceiling -- with the bank that set it -- beats letting
        someone submit 360 and watch every bank decline.

        Parameters
        ----------
        family : str
            A family key from GET /api/banks/families.

        category : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConstraintsOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare/constraints",
            method="GET",
            params={
                "family": family,
                "category": category,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConstraintsOut,
                    parse_obj_as(
                        type_=ConstraintsOut,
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

    def get_live_overview(
        self,
        *,
        digest: str,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LiveOverviewState]:
        """
        Poll for an overview that is being written.

        Deliberately never generates, for the reason the pool's GET does not either:
        a GET that costs a model call is not safe to retry, and this one is called
        on a timer.

        `missing` is the failure signal. A digest that is neither cached nor running
        was either never asked for or was asked for and did not survive its
        generation -- and the client, which posted before it started polling, is the
        one that can tell those apart.

        Parameters
        ----------
        digest : str
            The digest returned by POST /api/compare/overview.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LiveOverviewState]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare/overview",
            method="GET",
            params={
                "digest": digest,
                "locale": locale,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LiveOverviewState,
                    parse_obj_as(
                        type_=LiveOverviewState,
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

    def create_live_overview(
        self,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LiveOverviewState]:
        """
        Read whatever `/compare` is showing and say what it shows.

        **One call does both jobs.** The pool's equivalent is a GET to check and a
        POST to start, because there the client already knows the key -- the table
        id is in the URL it navigated to. Here the key is a hash of the page, and
        having the browser compute it would mean a SHA-256 over the same bytes in
        two languages agreeing forever; when that drifts it fails silently and looks
        like an overview that never arrives. So the client posts the page, the
        server hashes it, and the answer is either the finished overview or the
        digest to poll with.

        That makes this POST safe to repeat: the digest is the content, so asking
        twice for the same board serves the cache the second time, and a
        five-minute refresh over a board that has not moved costs nothing at all.

        No authentication, like the rest of this router. The cost is bounded by the
        digest cache, by the single-flight lock, and by the process-wide generation
        cap this shares with the pool.

        Parameters
        ----------
        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LiveOverviewState]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/compare/overview",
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
                    LiveOverviewState,
                    parse_obj_as(
                        type_=LiveOverviewState,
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


class AsyncRawCompareClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def finance(
        self,
        *,
        family: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ComparisonOut]:
        """
        One financing product at every bank that sells it.

        Payment schedules are omitted -- ten full schedules would be megabytes of
        rows nobody reads in a ranking. Fetch one from /api/banks/{bank}/finance.

        Parameters
        ----------
        family : str
            A family key from /api/banks/families.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]
            Optional customer-supplied monthly profit-rate scenario, as a percentage.

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ComparisonOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare/finance",
            method="GET",
            params={
                "family": family,
                "amount": amount,
                "term": term,
                "monthly_profit_rate": monthly_profit_rate,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    async def profit_share(
        self,
        *,
        amount: float,
        term: int,
        family: typing.Optional[str] = None,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ComparisonOut]:
        """
        One participation account at every bank that sells it.

        Parameters
        ----------
        amount : float

        term : int

        family : typing.Optional[str]

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ComparisonOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare/profit-share",
            method="GET",
            params={
                "family": family,
                "amount": amount,
                "term": term,
                "unit": unit,
                "currency": currency,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    async def exchange(
        self,
        *,
        source: str,
        target: str,
        amount: float,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ComparisonOut]:
        """
        The same conversion at every bank that converts.

        Each result carries `derived`. False means the bank converted it itself;
        True means we multiplied the bank's own quoted rate, which is the single
        agreed exception to "never compute a number ourselves". The UI must label
        a derived figure -- it is our arithmetic, not the bank's answer.

        Parameters
        ----------
        source : str

        target : str

        amount : float

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ComparisonOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare/exchange",
            method="GET",
            params={
                "source": source,
                "target": target,
                "amount": amount,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    async def card(
        self,
        *,
        amount: float,
        installments: int,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ComparisonOut]:
        """
        Every card at every bank that publishes a card calculator, ranked.

        Cards have no cross-bank family: each bank sells its own catalogue under
        its own names, so this quotes every card every in-scope bank publishes
        rather than one named product. A bank that states only a rate and no
        instalment sinks to the bottom of the ranking rather than winning it.

        Parameters
        ----------
        amount : float

        installments : int

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ComparisonOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare/card",
            method="GET",
            params={
                "amount": amount,
                "installments": installments,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ComparisonOut,
                    parse_obj_as(
                        type_=ComparisonOut,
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

    async def constraints(
        self,
        *,
        family: str,
        category: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ConstraintsOut]:
        """
        What the selected banks will accept, before anyone is asked.

        Read from the catalogues, which the provider layer caches, so a form can
        call this on every change without touching a bank endpoint each time.

        The value is `intersection`: Dünya's konut product stops at 84 months while
        the other five reach 120, so a run including Dünya can only ask for 84.
        Showing that as a ceiling -- with the bank that set it -- beats letting
        someone submit 360 and watch every bank decline.

        Parameters
        ----------
        family : str
            A family key from GET /api/banks/families.

        category : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConstraintsOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare/constraints",
            method="GET",
            params={
                "family": family,
                "category": category,
                "banks": banks,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConstraintsOut,
                    parse_obj_as(
                        type_=ConstraintsOut,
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

    async def get_live_overview(
        self,
        *,
        digest: str,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LiveOverviewState]:
        """
        Poll for an overview that is being written.

        Deliberately never generates, for the reason the pool's GET does not either:
        a GET that costs a model call is not safe to retry, and this one is called
        on a timer.

        `missing` is the failure signal. A digest that is neither cached nor running
        was either never asked for or was asked for and did not survive its
        generation -- and the client, which posted before it started polling, is the
        one that can tell those apart.

        Parameters
        ----------
        digest : str
            The digest returned by POST /api/compare/overview.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LiveOverviewState]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare/overview",
            method="GET",
            params={
                "digest": digest,
                "locale": locale,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LiveOverviewState,
                    parse_obj_as(
                        type_=LiveOverviewState,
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

    async def create_live_overview(
        self,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LiveOverviewState]:
        """
        Read whatever `/compare` is showing and say what it shows.

        **One call does both jobs.** The pool's equivalent is a GET to check and a
        POST to start, because there the client already knows the key -- the table
        id is in the URL it navigated to. Here the key is a hash of the page, and
        having the browser compute it would mean a SHA-256 over the same bytes in
        two languages agreeing forever; when that drifts it fails silently and looks
        like an overview that never arrives. So the client posts the page, the
        server hashes it, and the answer is either the finished overview or the
        digest to poll with.

        That makes this POST safe to repeat: the digest is the content, so asking
        twice for the same board serves the cache the second time, and a
        five-minute refresh over a board that has not moved costs nothing at all.

        No authentication, like the rest of this router. The cost is bounded by the
        digest cache, by the single-flight lock, and by the process-wide generation
        cap this shares with the pool.

        Parameters
        ----------
        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LiveOverviewState]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/compare/overview",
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
                    LiveOverviewState,
                    parse_obj_as(
                        type_=LiveOverviewState,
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
