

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
from ..types.auction_item_details_vm import AuctionItemDetailsVm
from ..types.auction_items_vm import AuctionItemsVm
from ..types.bid_dto import BidDto
from ..types.category import Category
from ..types.delivery_method import DeliveryMethod
from ..types.problem_details import ProblemDetails
from ..types.public_status import PublicStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAuctionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getauctions(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[AuctionItemsVm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AuctionItemsVm]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/Auctions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemsVm,
                    parse_obj_as(
                        type_=AuctionItemsVm,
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

    def getwonauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AuctionItemsVm]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AuctionItemsVm]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(user_id)}/won",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemsVm,
                    parse_obj_as(
                        type_=AuctionItemsVm,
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

    def getcreatedauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AuctionItemsVm]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AuctionItemsVm]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(user_id)}/created",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemsVm,
                    parse_obj_as(
                        type_=AuctionItemsVm,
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

    def getauction(
        self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AuctionItemDetailsVm]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AuctionItemDetailsVm]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(id)}/view",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemDetailsVm,
                    parse_obj_as(
                        type_=AuctionItemDetailsVm,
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

    def addauction(
        self,
        *,
        title: str,
        description: str,
        images: typing.Sequence[str],
        start_date: dt.datetime,
        end_date: dt.datetime,
        category: Category,
        starting_bid_amount: float,
        buy_it_now_price: float,
        reserve_price: float,
        delivery_method: DeliveryMethod,
        id: typing.Optional[int] = OMIT,
        public_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        current_bid_amount: typing.Optional[float] = OMIT,
        status: typing.Optional[int] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        bidding_history: typing.Optional[typing.Sequence[BidDto]] = OMIT,
        lat: typing.Optional[float] = OMIT,
        lon: typing.Optional[float] = OMIT,
        winning_bidder: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[int]:
        """
        Parameters
        ----------
        title : str

        description : str

        images : typing.Sequence[str]

        start_date : dt.datetime

        end_date : dt.datetime

        category : Category

        starting_bid_amount : float

        buy_it_now_price : float

        reserve_price : float

        delivery_method : DeliveryMethod

        id : typing.Optional[int]

        public_id : typing.Optional[str]

        created_by : typing.Optional[str]

        currency_id : typing.Optional[int]

        current_bid_amount : typing.Optional[float]

        status : typing.Optional[int]

        public_status : typing.Optional[PublicStatus]

        bidding_history : typing.Optional[typing.Sequence[BidDto]]

        lat : typing.Optional[float]

        lon : typing.Optional[float]

        winning_bidder : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[int]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/Auctions/new",
            method="POST",
            json={
                "id": id,
                "publicId": public_id,
                "createdBy": created_by,
                "title": title,
                "description": description,
                "images": images,
                "startDate": start_date,
                "endDate": end_date,
                "category": category,
                "startingBidAmount": starting_bid_amount,
                "currencyId": currency_id,
                "currentBidAmount": current_bid_amount,
                "buyItNowPrice": buy_it_now_price,
                "reservePrice": reserve_price,
                "deliveryMethod": delivery_method,
                "status": status,
                "publicStatus": public_status,
                "biddingHistory": convert_and_respect_annotation_metadata(
                    object_=bidding_history, annotation=typing.Sequence[BidDto], direction="write"
                ),
                "lat": lat,
                "lon": lon,
                "winningBidder": winning_bidder,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    int,
                    parse_obj_as(
                        type_=int,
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

    def putauctionitem(
        self,
        id_: int,
        *,
        title: str,
        description: str,
        images: typing.Sequence[str],
        start_date: dt.datetime,
        end_date: dt.datetime,
        category: Category,
        starting_bid_amount: float,
        buy_it_now_price: float,
        reserve_price: float,
        delivery_method: DeliveryMethod,
        id: typing.Optional[int] = OMIT,
        public_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        current_bid_amount: typing.Optional[float] = OMIT,
        status: typing.Optional[int] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        bidding_history: typing.Optional[typing.Sequence[BidDto]] = OMIT,
        lat: typing.Optional[float] = OMIT,
        lon: typing.Optional[float] = OMIT,
        winning_bidder: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : int

        title : str

        description : str

        images : typing.Sequence[str]

        start_date : dt.datetime

        end_date : dt.datetime

        category : Category

        starting_bid_amount : float

        buy_it_now_price : float

        reserve_price : float

        delivery_method : DeliveryMethod

        id : typing.Optional[int]

        public_id : typing.Optional[str]

        created_by : typing.Optional[str]

        currency_id : typing.Optional[int]

        current_bid_amount : typing.Optional[float]

        status : typing.Optional[int]

        public_status : typing.Optional[PublicStatus]

        bidding_history : typing.Optional[typing.Sequence[BidDto]]

        lat : typing.Optional[float]

        lon : typing.Optional[float]

        winning_bidder : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "publicId": public_id,
                "createdBy": created_by,
                "title": title,
                "description": description,
                "images": images,
                "startDate": start_date,
                "endDate": end_date,
                "category": category,
                "startingBidAmount": starting_bid_amount,
                "currencyId": currency_id,
                "currentBidAmount": current_bid_amount,
                "buyItNowPrice": buy_it_now_price,
                "reservePrice": reserve_price,
                "deliveryMethod": delivery_method,
                "status": status,
                "publicStatus": public_status,
                "biddingHistory": convert_and_respect_annotation_metadata(
                    object_=bidding_history, annotation=typing.Sequence[BidDto], direction="write"
                ),
                "lat": lat,
                "lon": lon,
                "winningBidder": winning_bidder,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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

    def deleteauctionitem(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def buyauctionitem(
        self,
        auction_item_id: int,
        user_id: typing.Optional[str],
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        auction_item_id : int

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(auction_item_id)}/buy/{encode_path_param(user_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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

    def validateauctionitem(
        self,
        user_id: typing.Optional[str],
        auction_item_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        auction_item_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(user_id)}/validate/{encode_path_param(auction_item_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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

    def placeauctionbid(
        self,
        auction_item_id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        auction_item_id: typing.Optional[int] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        amount: typing.Optional[float] = OMIT,
        created_utc: typing.Optional[dt.datetime] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        auction_item_id_ : int

        id : typing.Optional[int]

        auction_item_id : typing.Optional[int]

        created_by : typing.Optional[str]

        amount : typing.Optional[float]

        created_utc : typing.Optional[dt.datetime]

        currency_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(auction_item_id_)}/bid",
            method="POST",
            json={
                "id": id,
                "auctionItemId": auction_item_id,
                "createdBy": created_by,
                "amount": amount,
                "createdUtc": created_utc,
                "currencyId": currency_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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


class AsyncRawAuctionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getauctions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AuctionItemsVm]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AuctionItemsVm]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/Auctions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemsVm,
                    parse_obj_as(
                        type_=AuctionItemsVm,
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

    async def getwonauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AuctionItemsVm]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AuctionItemsVm]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(user_id)}/won",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemsVm,
                    parse_obj_as(
                        type_=AuctionItemsVm,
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

    async def getcreatedauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AuctionItemsVm]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AuctionItemsVm]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(user_id)}/created",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemsVm,
                    parse_obj_as(
                        type_=AuctionItemsVm,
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

    async def getauction(
        self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AuctionItemDetailsVm]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AuctionItemDetailsVm]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(id)}/view",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuctionItemDetailsVm,
                    parse_obj_as(
                        type_=AuctionItemDetailsVm,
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

    async def addauction(
        self,
        *,
        title: str,
        description: str,
        images: typing.Sequence[str],
        start_date: dt.datetime,
        end_date: dt.datetime,
        category: Category,
        starting_bid_amount: float,
        buy_it_now_price: float,
        reserve_price: float,
        delivery_method: DeliveryMethod,
        id: typing.Optional[int] = OMIT,
        public_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        current_bid_amount: typing.Optional[float] = OMIT,
        status: typing.Optional[int] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        bidding_history: typing.Optional[typing.Sequence[BidDto]] = OMIT,
        lat: typing.Optional[float] = OMIT,
        lon: typing.Optional[float] = OMIT,
        winning_bidder: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[int]:
        """
        Parameters
        ----------
        title : str

        description : str

        images : typing.Sequence[str]

        start_date : dt.datetime

        end_date : dt.datetime

        category : Category

        starting_bid_amount : float

        buy_it_now_price : float

        reserve_price : float

        delivery_method : DeliveryMethod

        id : typing.Optional[int]

        public_id : typing.Optional[str]

        created_by : typing.Optional[str]

        currency_id : typing.Optional[int]

        current_bid_amount : typing.Optional[float]

        status : typing.Optional[int]

        public_status : typing.Optional[PublicStatus]

        bidding_history : typing.Optional[typing.Sequence[BidDto]]

        lat : typing.Optional[float]

        lon : typing.Optional[float]

        winning_bidder : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[int]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/Auctions/new",
            method="POST",
            json={
                "id": id,
                "publicId": public_id,
                "createdBy": created_by,
                "title": title,
                "description": description,
                "images": images,
                "startDate": start_date,
                "endDate": end_date,
                "category": category,
                "startingBidAmount": starting_bid_amount,
                "currencyId": currency_id,
                "currentBidAmount": current_bid_amount,
                "buyItNowPrice": buy_it_now_price,
                "reservePrice": reserve_price,
                "deliveryMethod": delivery_method,
                "status": status,
                "publicStatus": public_status,
                "biddingHistory": convert_and_respect_annotation_metadata(
                    object_=bidding_history, annotation=typing.Sequence[BidDto], direction="write"
                ),
                "lat": lat,
                "lon": lon,
                "winningBidder": winning_bidder,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    int,
                    parse_obj_as(
                        type_=int,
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

    async def putauctionitem(
        self,
        id_: int,
        *,
        title: str,
        description: str,
        images: typing.Sequence[str],
        start_date: dt.datetime,
        end_date: dt.datetime,
        category: Category,
        starting_bid_amount: float,
        buy_it_now_price: float,
        reserve_price: float,
        delivery_method: DeliveryMethod,
        id: typing.Optional[int] = OMIT,
        public_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        current_bid_amount: typing.Optional[float] = OMIT,
        status: typing.Optional[int] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        bidding_history: typing.Optional[typing.Sequence[BidDto]] = OMIT,
        lat: typing.Optional[float] = OMIT,
        lon: typing.Optional[float] = OMIT,
        winning_bidder: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : int

        title : str

        description : str

        images : typing.Sequence[str]

        start_date : dt.datetime

        end_date : dt.datetime

        category : Category

        starting_bid_amount : float

        buy_it_now_price : float

        reserve_price : float

        delivery_method : DeliveryMethod

        id : typing.Optional[int]

        public_id : typing.Optional[str]

        created_by : typing.Optional[str]

        currency_id : typing.Optional[int]

        current_bid_amount : typing.Optional[float]

        status : typing.Optional[int]

        public_status : typing.Optional[PublicStatus]

        bidding_history : typing.Optional[typing.Sequence[BidDto]]

        lat : typing.Optional[float]

        lon : typing.Optional[float]

        winning_bidder : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "publicId": public_id,
                "createdBy": created_by,
                "title": title,
                "description": description,
                "images": images,
                "startDate": start_date,
                "endDate": end_date,
                "category": category,
                "startingBidAmount": starting_bid_amount,
                "currencyId": currency_id,
                "currentBidAmount": current_bid_amount,
                "buyItNowPrice": buy_it_now_price,
                "reservePrice": reserve_price,
                "deliveryMethod": delivery_method,
                "status": status,
                "publicStatus": public_status,
                "biddingHistory": convert_and_respect_annotation_metadata(
                    object_=bidding_history, annotation=typing.Sequence[BidDto], direction="write"
                ),
                "lat": lat,
                "lon": lon,
                "winningBidder": winning_bidder,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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

    async def deleteauctionitem(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def buyauctionitem(
        self,
        auction_item_id: int,
        user_id: typing.Optional[str],
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        auction_item_id : int

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(auction_item_id)}/buy/{encode_path_param(user_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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

    async def validateauctionitem(
        self,
        user_id: typing.Optional[str],
        auction_item_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        auction_item_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(user_id)}/validate/{encode_path_param(auction_item_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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

    async def placeauctionbid(
        self,
        auction_item_id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        auction_item_id: typing.Optional[int] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        amount: typing.Optional[float] = OMIT,
        created_utc: typing.Optional[dt.datetime] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        auction_item_id_ : int

        id : typing.Optional[int]

        auction_item_id : typing.Optional[int]

        created_by : typing.Optional[str]

        amount : typing.Optional[float]

        created_utc : typing.Optional[dt.datetime]

        currency_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/Auctions/{encode_path_param(auction_item_id_)}/bid",
            method="POST",
            json={
                "id": id,
                "auctionItemId": auction_item_id,
                "createdBy": created_by,
                "amount": amount,
                "createdUtc": created_utc,
                "currencyId": currency_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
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
