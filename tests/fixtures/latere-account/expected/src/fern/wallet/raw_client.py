

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_implemented_error import NotImplementedError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.checkout import Checkout
from ..types.error import Error
from ..types.forecast import Forecast
from ..types.spend import Spend
from ..types.wallet import Wallet
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWalletClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_wallet(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Wallet]:
        """
        The wallet of the caller's context, which every turn priced above zero is charged to: its state, the credit left, whether it has ever held bought credit, the person's next recurring grant, and what adding credit takes where the caller may add it, or, for an organization that pays after it spends, when its monthly limit opens again. A member of an organization reads the state alone, and that date. The read posts no recurring grant.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Wallet]
            The wallet.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/account/wallet",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Wallet,
                    parse_obj_as(
                        type_=Wallet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def start_checkout(
        self,
        *,
        amount_micro: int,
        cancel_url: str,
        success_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Checkout]:
        """
        Opens a payment page for credit in the wallet of the caller's context and answers its address, which the product sends the person to. The person's own wallet in the personal context; an organization's, which its owners and admins add to, in an organization's. The amount is rounded down to whole cents and is at least the wallet read's `top_up.min_micro`; what it adds is fixed when the page opens, under the spread in force then. The page returns the person to `success_url` once they paid and to `cancel_url` when they leave without paying, each an address of a Latere product. The credit arrives once the payment processor confirms the payment, usually within a minute of the return, and each payment adds credit once. A page left unpaid adds nothing, and two requests open two pages.

        Parameters
        ----------
        amount_micro : int
            What the person pays, in micro-USD.

        cancel_url : str
            Where the payment page sends the person when they leave without paying, on the origin of a Latere product.

        success_url : str
            Where the payment page sends the person once they paid: an absolute address on the origin of a Latere product.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Checkout]
            The payment page.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/account/wallet/checkout",
            method="POST",
            json={
                "amount_micro": amount_micro,
                "cancel_url": cancel_url,
                "success_url": success_url,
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
                    Checkout,
                    parse_obj_as(
                        type_=Checkout,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def read_forecast(
        self, *, tz: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Forecast]:
        """
        What the caller will have spent by the end of the calendar month in their time zone, and whether their credit lasts that long. Their own conversations are expected to cost their average a day over the last 28 days, and each trigger of theirs is simulated run by run to the month's end: a schedule at its fire times, a trigger on events at its runs a day over the last 28 days, a follow-up at its time, each run at the mean cost of its latest five. A run is skipped where the trigger's weekly allowance is at or past over the 7 days before it, and where the proactive pool is spent then, the pool being today's share of the credit left at that moment and the week's proactive spend; with no credit left, nothing priced runs. A follow-up in a conversation the person started is billed as their own spending, so it is counted in their half (`half` is `person_led`); one in a conversation another trigger started is inside that trigger's month (`counted_in`). For every day ahead, `expected_proactive_micro` is the expected cost of the items whose `half` is `proactive` and that name no `counted_in`, so those items' months and `unlisted_proactive_micro` add up to the proactive half. The pause of every trigger at once is not applied. The days are the zone's; each hour of spending is counted on the day its start falls on there. The personal context only.

        Parameters
        ----------
        tz : typing.Optional[str]
            The IANA time zone the month is read in, such as `Europe/Berlin`: the zone the person's schedules run in. UTC when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Forecast]
            The month's forecast.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/account/wallet/forecast",
            method="GET",
            params={
                "tz": tz,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Forecast,
                    parse_obj_as(
                        type_=Forecast,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def read_spend(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Spend]:
        """
        The caller's spending by day, and where their share for proactive work stands. Proactive work is what runs with nobody watching, counted here by session: what a session a trigger's firing started spends is proactive, and what a session the person started spends is theirs, a turn a wake begins in it included. Each entry of `days` is a UTC day, oldest first and today last, in micro-USD. A share of the person's credit goes to proactive work: `share_bps` is a fifth until the person has spent for 28 days, and then moves once a week halfway toward one less the part of their credit they spent themselves over the last 28 days, between a twentieth and a half. `pool_micro` is that share of `spendable_micro` and `proactive_week_micro`, what proactive work spent in the last 7 days, so what it spent does not shrink its own pool. Once the week's proactive spend reaches the pool, a trigger's firing and a wake start nothing (`proactive_share_spent`) until the oldest spend leaves the 7 days, and a trigger an agent proposes names a weekly allowance no larger than the pool. Spending reaches this read a few minutes after the turn that spent it. Reading it may move the share, when its week is due. The personal context only.

        Parameters
        ----------
        days : typing.Optional[int]
            How many UTC days to answer, today's included: 1 to 90, 28 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Spend]
            The spending and the share.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/account/wallet/spend",
            method="GET",
            params={
                "days": days,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Spend,
                    parse_obj_as(
                        type_=Spend,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawWalletClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_wallet(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Wallet]:
        """
        The wallet of the caller's context, which every turn priced above zero is charged to: its state, the credit left, whether it has ever held bought credit, the person's next recurring grant, and what adding credit takes where the caller may add it, or, for an organization that pays after it spends, when its monthly limit opens again. A member of an organization reads the state alone, and that date. The read posts no recurring grant.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Wallet]
            The wallet.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/account/wallet",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Wallet,
                    parse_obj_as(
                        type_=Wallet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def start_checkout(
        self,
        *,
        amount_micro: int,
        cancel_url: str,
        success_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Checkout]:
        """
        Opens a payment page for credit in the wallet of the caller's context and answers its address, which the product sends the person to. The person's own wallet in the personal context; an organization's, which its owners and admins add to, in an organization's. The amount is rounded down to whole cents and is at least the wallet read's `top_up.min_micro`; what it adds is fixed when the page opens, under the spread in force then. The page returns the person to `success_url` once they paid and to `cancel_url` when they leave without paying, each an address of a Latere product. The credit arrives once the payment processor confirms the payment, usually within a minute of the return, and each payment adds credit once. A page left unpaid adds nothing, and two requests open two pages.

        Parameters
        ----------
        amount_micro : int
            What the person pays, in micro-USD.

        cancel_url : str
            Where the payment page sends the person when they leave without paying, on the origin of a Latere product.

        success_url : str
            Where the payment page sends the person once they paid: an absolute address on the origin of a Latere product.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Checkout]
            The payment page.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/account/wallet/checkout",
            method="POST",
            json={
                "amount_micro": amount_micro,
                "cancel_url": cancel_url,
                "success_url": success_url,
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
                    Checkout,
                    parse_obj_as(
                        type_=Checkout,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def read_forecast(
        self, *, tz: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Forecast]:
        """
        What the caller will have spent by the end of the calendar month in their time zone, and whether their credit lasts that long. Their own conversations are expected to cost their average a day over the last 28 days, and each trigger of theirs is simulated run by run to the month's end: a schedule at its fire times, a trigger on events at its runs a day over the last 28 days, a follow-up at its time, each run at the mean cost of its latest five. A run is skipped where the trigger's weekly allowance is at or past over the 7 days before it, and where the proactive pool is spent then, the pool being today's share of the credit left at that moment and the week's proactive spend; with no credit left, nothing priced runs. A follow-up in a conversation the person started is billed as their own spending, so it is counted in their half (`half` is `person_led`); one in a conversation another trigger started is inside that trigger's month (`counted_in`). For every day ahead, `expected_proactive_micro` is the expected cost of the items whose `half` is `proactive` and that name no `counted_in`, so those items' months and `unlisted_proactive_micro` add up to the proactive half. The pause of every trigger at once is not applied. The days are the zone's; each hour of spending is counted on the day its start falls on there. The personal context only.

        Parameters
        ----------
        tz : typing.Optional[str]
            The IANA time zone the month is read in, such as `Europe/Berlin`: the zone the person's schedules run in. UTC when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Forecast]
            The month's forecast.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/account/wallet/forecast",
            method="GET",
            params={
                "tz": tz,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Forecast,
                    parse_obj_as(
                        type_=Forecast,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def read_spend(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Spend]:
        """
        The caller's spending by day, and where their share for proactive work stands. Proactive work is what runs with nobody watching, counted here by session: what a session a trigger's firing started spends is proactive, and what a session the person started spends is theirs, a turn a wake begins in it included. Each entry of `days` is a UTC day, oldest first and today last, in micro-USD. A share of the person's credit goes to proactive work: `share_bps` is a fifth until the person has spent for 28 days, and then moves once a week halfway toward one less the part of their credit they spent themselves over the last 28 days, between a twentieth and a half. `pool_micro` is that share of `spendable_micro` and `proactive_week_micro`, what proactive work spent in the last 7 days, so what it spent does not shrink its own pool. Once the week's proactive spend reaches the pool, a trigger's firing and a wake start nothing (`proactive_share_spent`) until the oldest spend leaves the 7 days, and a trigger an agent proposes names a weekly allowance no larger than the pool. Spending reaches this read a few minutes after the turn that spent it. Reading it may move the share, when its week is due. The personal context only.

        Parameters
        ----------
        days : typing.Optional[int]
            How many UTC days to answer, today's included: 1 to 90, 28 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Spend]
            The spending and the share.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/account/wallet/spend",
            method="GET",
            params={
                "days": days,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Spend,
                    parse_obj_as(
                        type_=Spend,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
