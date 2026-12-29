

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.bank_out import BankOut
from ..types.card_installment_quote_out import CardInstallmentQuoteOut
from ..types.family_out import FamilyOut
from ..types.finance_quote_out import FinanceQuoteOut
from ..types.mile_rate_out import MileRateOut
from ..types.product_out import ProductOut
from ..types.profit_share_quote_out import ProfitShareQuoteOut
from ..types.rate_out import RateOut
from pydantic import ValidationError


class RawBanksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def all_banks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BankOut]]:
        """
        Every bank, what it publishes, and what is currently in maintenance.

        All ten are listed, including the two with no callable endpoint. A bank that
        publishes nothing is a legitimate answer with a reason in `notes`, not an
        omission.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BankOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/banks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BankOut],
                    parse_obj_as(
                        type_=typing.List[BankOut],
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

    def product_families(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FamilyOut]]:
        """
        The product families that make two banks comparable.

        Declared ahead of /{bank} so the literal path wins the match -- otherwise
        "families" is read as a bank name and every request 404s.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FamilyOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/banks/families",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FamilyOut],
                    parse_obj_as(
                        type_=typing.List[FamilyOut],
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

    def one_bank(self, bank: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[BankOut]:
        """
        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BankOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BankOut,
                    parse_obj_as(
                        type_=BankOut,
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

    def bank_products(
        self,
        bank: str,
        *,
        category: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ProductOut]]:
        """
        A bank's own catalogue, as the bank publishes it.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        category : typing.Optional[str]
            finance | profit_share

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ProductOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/products",
            method="GET",
            params={
                "category": category,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ProductOut],
                    parse_obj_as(
                        type_=typing.List[ProductOut],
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

    def bank_finance_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FinanceQuoteOut]:
        """
        A live financing quote, including the full payment schedule.

        The number is the bank's own. Nothing here recomputes an installment or
        fills a gap with a formula -- an endpoint that will not answer is reported
        as not answering.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str
            A product code from /products.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FinanceQuoteOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/finance",
            method="GET",
            params={
                "product": product,
                "amount": amount,
                "term": term,
                "monthly_profit_rate": monthly_profit_rate,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FinanceQuoteOut,
                    parse_obj_as(
                        type_=FinanceQuoteOut,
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

    def bank_profit_share_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProfitShareQuoteOut]:
        """
        A live participation-account quote.

        Banks disagree about whether a product takes a term in days or months, so
        the response repeats the unit that actually answered rather than echoing
        the one that was asked for.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str

        amount : float

        term : int

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProfitShareQuoteOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/profit-share",
            method="GET",
            params={
                "product": product,
                "amount": amount,
                "term": term,
                "unit": unit,
                "currency": currency,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProfitShareQuoteOut,
                    parse_obj_as(
                        type_=ProfitShareQuoteOut,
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

    def bank_rates(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[RateOut]]:
        """
        A bank's FX and gold table, with the timestamp it was quoted at.

        Cached for a few seconds, and only here. The board is a live page: it polls,
        and without this every tab refreshing would be its own request to the bank.
        Two of these boards are page reads and one bank fingerprints TLS, so the
        browser polls freely and the banks see one request per TTL.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RateOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/rates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RateOut],
                    parse_obj_as(
                        type_=typing.List[RateOut],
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

    def bank_card_quote(
        self,
        bank: str,
        *,
        card: str,
        amount: float,
        installments: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CardInstallmentQuoteOut]:
        """
        An instalment plan for a credit-card purchase.

        Only two banks publish this (Kuveyt Türk, Vakıf). Kuveyt Türk's own card
        catalogue has a duplicate code -- `BP` names two different cards -- so a
        caller quoting `BP` gets whichever the catalogue lists first; this is a
        known gap in the bank's own data, not something resolved here.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        card : str
            A card code from GET /{bank}/products?category=card.

        amount : float

        installments : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CardInstallmentQuoteOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/card",
            method="GET",
            params={
                "card": card,
                "amount": amount,
                "installments": installments,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CardInstallmentQuoteOut,
                    parse_obj_as(
                        type_=CardInstallmentQuoteOut,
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

    def bank_mile_rates(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[MileRateOut]]:
        """
        Miles earned per lira, by card, tier and spending category.

        Kuveyt Türk is the only publisher, and its table is 567 rows -- every
        combination of card, membership tier and category. Filtering by card or
        category happens in the frontend rather than as query parameters here,
        which would need their own "list the valid values" endpoints to be usable.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MileRateOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/miles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MileRateOut],
                    parse_obj_as(
                        type_=typing.List[MileRateOut],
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


class AsyncRawBanksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def all_banks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BankOut]]:
        """
        Every bank, what it publishes, and what is currently in maintenance.

        All ten are listed, including the two with no callable endpoint. A bank that
        publishes nothing is a legitimate answer with a reason in `notes`, not an
        omission.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BankOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/banks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BankOut],
                    parse_obj_as(
                        type_=typing.List[BankOut],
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

    async def product_families(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FamilyOut]]:
        """
        The product families that make two banks comparable.

        Declared ahead of /{bank} so the literal path wins the match -- otherwise
        "families" is read as a bank name and every request 404s.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FamilyOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/banks/families",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FamilyOut],
                    parse_obj_as(
                        type_=typing.List[FamilyOut],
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

    async def one_bank(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BankOut]:
        """
        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BankOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BankOut,
                    parse_obj_as(
                        type_=BankOut,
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

    async def bank_products(
        self,
        bank: str,
        *,
        category: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ProductOut]]:
        """
        A bank's own catalogue, as the bank publishes it.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        category : typing.Optional[str]
            finance | profit_share

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ProductOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/products",
            method="GET",
            params={
                "category": category,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ProductOut],
                    parse_obj_as(
                        type_=typing.List[ProductOut],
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

    async def bank_finance_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FinanceQuoteOut]:
        """
        A live financing quote, including the full payment schedule.

        The number is the bank's own. Nothing here recomputes an installment or
        fills a gap with a formula -- an endpoint that will not answer is reported
        as not answering.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str
            A product code from /products.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FinanceQuoteOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/finance",
            method="GET",
            params={
                "product": product,
                "amount": amount,
                "term": term,
                "monthly_profit_rate": monthly_profit_rate,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FinanceQuoteOut,
                    parse_obj_as(
                        type_=FinanceQuoteOut,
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

    async def bank_profit_share_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProfitShareQuoteOut]:
        """
        A live participation-account quote.

        Banks disagree about whether a product takes a term in days or months, so
        the response repeats the unit that actually answered rather than echoing
        the one that was asked for.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str

        amount : float

        term : int

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProfitShareQuoteOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/profit-share",
            method="GET",
            params={
                "product": product,
                "amount": amount,
                "term": term,
                "unit": unit,
                "currency": currency,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProfitShareQuoteOut,
                    parse_obj_as(
                        type_=ProfitShareQuoteOut,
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

    async def bank_rates(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[RateOut]]:
        """
        A bank's FX and gold table, with the timestamp it was quoted at.

        Cached for a few seconds, and only here. The board is a live page: it polls,
        and without this every tab refreshing would be its own request to the bank.
        Two of these boards are page reads and one bank fingerprints TLS, so the
        browser polls freely and the banks see one request per TTL.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RateOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/rates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RateOut],
                    parse_obj_as(
                        type_=typing.List[RateOut],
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

    async def bank_card_quote(
        self,
        bank: str,
        *,
        card: str,
        amount: float,
        installments: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CardInstallmentQuoteOut]:
        """
        An instalment plan for a credit-card purchase.

        Only two banks publish this (Kuveyt Türk, Vakıf). Kuveyt Türk's own card
        catalogue has a duplicate code -- `BP` names two different cards -- so a
        caller quoting `BP` gets whichever the catalogue lists first; this is a
        known gap in the bank's own data, not something resolved here.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        card : str
            A card code from GET /{bank}/products?category=card.

        amount : float

        installments : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CardInstallmentQuoteOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/card",
            method="GET",
            params={
                "card": card,
                "amount": amount,
                "installments": installments,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CardInstallmentQuoteOut,
                    parse_obj_as(
                        type_=CardInstallmentQuoteOut,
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

    async def bank_mile_rates(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[MileRateOut]]:
        """
        Miles earned per lira, by card, tier and spending category.

        Kuveyt Türk is the only publisher, and its table is 567 rows -- every
        combination of card, membership tier and category. Filtering by card or
        category happens in the frontend rather than as query parameters here,
        which would need their own "list the valid values" endpoints to be usable.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MileRateOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/banks/{encode_path_param(bank)}/miles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MileRateOut],
                    parse_obj_as(
                        type_=typing.List[MileRateOut],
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
