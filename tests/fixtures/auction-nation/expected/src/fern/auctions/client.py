

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auction_item_details_vm import AuctionItemDetailsVm
from ..types.auction_items_vm import AuctionItemsVm
from ..types.bid_dto import BidDto
from ..types.category import Category
from ..types.delivery_method import DeliveryMethod
from ..types.public_status import PublicStatus
from .raw_client import AsyncRawAuctionsClient, RawAuctionsClient


OMIT = typing.cast(typing.Any, ...)


class AuctionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuctionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuctionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuctionsClient
        """
        return self._raw_client

    def getauctions(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuctionItemsVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemsVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.getauctions()
        """
        _response = self._raw_client.getauctions(request_options=request_options)
        return _response.data

    def getwonauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuctionItemsVm:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemsVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.getwonauctionsbyuserid(
            user_id="userId",
        )
        """
        _response = self._raw_client.getwonauctionsbyuserid(user_id, request_options=request_options)
        return _response.data

    def getcreatedauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuctionItemsVm:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemsVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.getcreatedauctionsbyuserid(
            user_id="userId",
        )
        """
        _response = self._raw_client.getcreatedauctionsbyuserid(user_id, request_options=request_options)
        return _response.data

    def getauction(
        self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuctionItemDetailsVm:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemDetailsVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.getauction(
            id="id",
        )
        """
        _response = self._raw_client.getauction(id, request_options=request_options)
        return _response.data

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
    ) -> int:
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
        int


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.addauction(
            title="title",
            description="description",
            images=["images"],
            start_date=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            end_date=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            category=1,
            starting_bid_amount=1.1,
            buy_it_now_price=1.1,
            reserve_price=1.1,
            delivery_method=1,
        )
        """
        _response = self._raw_client.addauction(
            title=title,
            description=description,
            images=images,
            start_date=start_date,
            end_date=end_date,
            category=category,
            starting_bid_amount=starting_bid_amount,
            buy_it_now_price=buy_it_now_price,
            reserve_price=reserve_price,
            delivery_method=delivery_method,
            id=id,
            public_id=public_id,
            created_by=created_by,
            currency_id=currency_id,
            current_bid_amount=current_bid_amount,
            status=status,
            public_status=public_status,
            bidding_history=bidding_history,
            lat=lat,
            lon=lon,
            winning_bidder=winning_bidder,
            request_options=request_options,
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.putauctionitem(
            id_=1,
            title="title",
            description="description",
            images=["images"],
            start_date=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            end_date=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            category=1,
            starting_bid_amount=1.1,
            buy_it_now_price=1.1,
            reserve_price=1.1,
            delivery_method=1,
        )
        """
        _response = self._raw_client.putauctionitem(
            id_,
            title=title,
            description=description,
            images=images,
            start_date=start_date,
            end_date=end_date,
            category=category,
            starting_bid_amount=starting_bid_amount,
            buy_it_now_price=buy_it_now_price,
            reserve_price=reserve_price,
            delivery_method=delivery_method,
            id=id,
            public_id=public_id,
            created_by=created_by,
            currency_id=currency_id,
            current_bid_amount=current_bid_amount,
            status=status,
            public_status=public_status,
            bidding_history=bidding_history,
            lat=lat,
            lon=lon,
            winning_bidder=winning_bidder,
            request_options=request_options,
        )
        return _response.data

    def deleteauctionitem(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.deleteauctionitem(
            id=1,
        )
        """
        _response = self._raw_client.deleteauctionitem(id, request_options=request_options)
        return _response.data

    def buyauctionitem(
        self,
        auction_item_id: int,
        user_id: typing.Optional[str],
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        auction_item_id : int

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.buyauctionitem(
            auction_item_id=1,
            user_id="userId",
        )
        """
        _response = self._raw_client.buyauctionitem(auction_item_id, user_id, request_options=request_options)
        return _response.data

    def validateauctionitem(
        self,
        user_id: typing.Optional[str],
        auction_item_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        auction_item_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.validateauctionitem(
            user_id="userId",
            auction_item_id=1,
        )
        """
        _response = self._raw_client.validateauctionitem(user_id, auction_item_id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.auctions.placeauctionbid(
            auction_item_id_=1,
        )
        """
        _response = self._raw_client.placeauctionbid(
            auction_item_id_,
            id=id,
            auction_item_id=auction_item_id,
            created_by=created_by,
            amount=amount,
            created_utc=created_utc,
            currency_id=currency_id,
            request_options=request_options,
        )
        return _response.data


class AsyncAuctionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuctionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuctionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuctionsClient
        """
        return self._raw_client

    async def getauctions(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuctionItemsVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemsVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.getauctions()


        asyncio.run(main())
        """
        _response = await self._raw_client.getauctions(request_options=request_options)
        return _response.data

    async def getwonauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuctionItemsVm:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemsVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.getwonauctionsbyuserid(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getwonauctionsbyuserid(user_id, request_options=request_options)
        return _response.data

    async def getcreatedauctionsbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuctionItemsVm:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemsVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.getcreatedauctionsbyuserid(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getcreatedauctionsbyuserid(user_id, request_options=request_options)
        return _response.data

    async def getauction(
        self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuctionItemDetailsVm:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuctionItemDetailsVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.getauction(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getauction(id, request_options=request_options)
        return _response.data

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
    ) -> int:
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
        int


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.addauction(
                title="title",
                description="description",
                images=["images"],
                start_date=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                end_date=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                category=1,
                starting_bid_amount=1.1,
                buy_it_now_price=1.1,
                reserve_price=1.1,
                delivery_method=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.addauction(
            title=title,
            description=description,
            images=images,
            start_date=start_date,
            end_date=end_date,
            category=category,
            starting_bid_amount=starting_bid_amount,
            buy_it_now_price=buy_it_now_price,
            reserve_price=reserve_price,
            delivery_method=delivery_method,
            id=id,
            public_id=public_id,
            created_by=created_by,
            currency_id=currency_id,
            current_bid_amount=current_bid_amount,
            status=status,
            public_status=public_status,
            bidding_history=bidding_history,
            lat=lat,
            lon=lon,
            winning_bidder=winning_bidder,
            request_options=request_options,
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.putauctionitem(
                id_=1,
                title="title",
                description="description",
                images=["images"],
                start_date=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                end_date=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                category=1,
                starting_bid_amount=1.1,
                buy_it_now_price=1.1,
                reserve_price=1.1,
                delivery_method=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.putauctionitem(
            id_,
            title=title,
            description=description,
            images=images,
            start_date=start_date,
            end_date=end_date,
            category=category,
            starting_bid_amount=starting_bid_amount,
            buy_it_now_price=buy_it_now_price,
            reserve_price=reserve_price,
            delivery_method=delivery_method,
            id=id,
            public_id=public_id,
            created_by=created_by,
            currency_id=currency_id,
            current_bid_amount=current_bid_amount,
            status=status,
            public_status=public_status,
            bidding_history=bidding_history,
            lat=lat,
            lon=lon,
            winning_bidder=winning_bidder,
            request_options=request_options,
        )
        return _response.data

    async def deleteauctionitem(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.deleteauctionitem(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deleteauctionitem(id, request_options=request_options)
        return _response.data

    async def buyauctionitem(
        self,
        auction_item_id: int,
        user_id: typing.Optional[str],
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        auction_item_id : int

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.buyauctionitem(
                auction_item_id=1,
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.buyauctionitem(auction_item_id, user_id, request_options=request_options)
        return _response.data

    async def validateauctionitem(
        self,
        user_id: typing.Optional[str],
        auction_item_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        auction_item_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.validateauctionitem(
                user_id="userId",
                auction_item_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validateauctionitem(
            user_id, auction_item_id, request_options=request_options
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.auctions.placeauctionbid(
                auction_item_id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.placeauctionbid(
            auction_item_id_,
            id=id,
            auction_item_id=auction_item_id,
            created_by=created_by,
            amount=amount,
            created_utc=created_utc,
            currency_id=currency_id,
            request_options=request_options,
        )
        return _response.data
