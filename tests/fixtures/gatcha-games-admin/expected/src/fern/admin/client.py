

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auction_id import AuctionId
from ..types.auction_status import AuctionStatus
from ..types.email import Email
from ..types.feedback_id import FeedbackId
from ..types.feedback_preview import FeedbackPreview
from ..types.feedback_with_username import FeedbackWithUsername
from ..types.gacha_attributes import GachaAttributes
from ..types.gacha_id import GachaId
from ..types.gacha_rarity import GachaRarity
from ..types.get_user_history200response import GetUserHistory200Response
from ..types.log import Log
from ..types.pool_id import PoolId
from ..types.user_full import UserFull
from ..types.user_id import UserId
from ..types.username import Username
from .raw_client import AsyncRawAdminClient, RawAdminClient
from .types.get_system_logs_request_level import GetSystemLogsRequestLevel
from .types.get_user_history_request_history_type import GetUserHistoryRequestHistoryType


OMIT = typing.cast(typing.Any, ...)


class AdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdminClient
        """
        return self._raw_client

    def update_auction(
        self,
        auction_uuid_path_param: AuctionId,
        *,
        auction_uuid: typing.Optional[str] = OMIT,
        status: typing.Optional[AuctionStatus] = OMIT,
        inventory_item_owner_id: typing.Optional[str] = OMIT,
        inventory_item_id: typing.Optional[str] = OMIT,
        starting_price: typing.Optional[float] = OMIT,
        current_bid: typing.Optional[float] = OMIT,
        current_bidder: typing.Optional[str] = OMIT,
        end_time: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the update of an auction.

        Parameters
        ----------
        auction_uuid_path_param : AuctionId

        auction_uuid : typing.Optional[str]
            UUID of the auction.

        status : typing.Optional[AuctionStatus]

        inventory_item_owner_id : typing.Optional[str]
            UUID of user.

        inventory_item_id : typing.Optional[str]
            UUID of single item.

        starting_price : typing.Optional[float]
            Initial price set for the auction

        current_bid : typing.Optional[float]
            Current highest bid

        current_bidder : typing.Optional[str]
            UUID of user.

        end_time : typing.Optional[dt.datetime]
            When the auction ends, in UTC timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import AuctionStatus, FernApi

        client = FernApi()
        client.admin.update_auction(
            auction_uuid_path_param="auction_uuid",
            auction_uuid="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            status=AuctionStatus.OPEN,
            inventory_item_owner_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            inventory_item_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            starting_price=0.8008282,
            current_bid=6.0274563,
            current_bidder="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            end_time=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.update_auction(
            auction_uuid_path_param,
            auction_uuid=auction_uuid,
            status=status,
            inventory_item_owner_id=inventory_item_owner_id,
            inventory_item_id=inventory_item_id,
            starting_price=starting_price,
            current_bid=current_bid,
            current_bidder=current_bidder,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

    def get_all_feedbacks(
        self, *, page_number: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FeedbackPreview]:
        """
        Allows to retrieve all feedbacks, paginated.

        Parameters
        ----------
        page_number : typing.Optional[int]
            Page number of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FeedbackPreview]
            Feedback Ids.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.get_all_feedbacks()
        """
        _response = self._raw_client.get_all_feedbacks(page_number=page_number, request_options=request_options)
        return _response.data

    def get_feedback_info(
        self, feedback_id: FeedbackId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeedbackWithUsername:
        """
        Returns infos on a feedback.

        Parameters
        ----------
        feedback_id : FeedbackId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeedbackWithUsername
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.get_feedback_info(
            feedback_id=7,
        )
        """
        _response = self._raw_client.get_feedback_info(feedback_id, request_options=request_options)
        return _response.data

    def create_gacha(
        self,
        *,
        gacha_uuid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        rarity: typing.Optional[GachaRarity] = OMIT,
        attributes: typing.Optional[GachaAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the creation of a gacha.

        Parameters
        ----------
        gacha_uuid : typing.Optional[str]
            UUID of the gacha

        name : typing.Optional[str]
            Name of the gacha

        rarity : typing.Optional[GachaRarity]

        attributes : typing.Optional[GachaAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, GachaAttributes, GachaRarity

        client = FernApi()
        client.admin.create_gacha(
            gacha_uuid="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="Tower of Gray",
            rarity=GachaRarity.RARE,
            attributes=GachaAttributes(
                power="A",
                speed="A",
                durability="A",
                precision="A",
                range="A",
                potential="A",
            ),
        )
        """
        _response = self._raw_client.create_gacha(
            gacha_uuid=gacha_uuid, name=name, rarity=rarity, attributes=attributes, request_options=request_options
        )
        return _response.data

    def delete_gacha(self, gacha_uuid: GachaId, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Allows the deletion of a gacha.

        Parameters
        ----------
        gacha_uuid : GachaId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.delete_gacha(
            gacha_uuid="gacha_uuid",
        )
        """
        _response = self._raw_client.delete_gacha(gacha_uuid, request_options=request_options)
        return _response.data

    def update_gacha(
        self,
        gacha_uuid_: GachaId,
        *,
        gacha_uuid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        rarity: typing.Optional[GachaRarity] = OMIT,
        attributes: typing.Optional[GachaAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the update of a gacha.

        Parameters
        ----------
        gacha_uuid_ : GachaId

        gacha_uuid : typing.Optional[str]
            UUID of the gacha

        name : typing.Optional[str]
            Name of the gacha

        rarity : typing.Optional[GachaRarity]

        attributes : typing.Optional[GachaAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, GachaAttributes, GachaRarity

        client = FernApi()
        client.admin.update_gacha(
            gacha_uuid_="gacha_uuid",
            gacha_uuid="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
            name="Tower of Gray",
            rarity=GachaRarity.RARE,
            attributes=GachaAttributes(
                power="A",
                speed="A",
                durability="A",
                precision="A",
                range="A",
                potential="A",
            ),
        )
        """
        _response = self._raw_client.update_gacha(
            gacha_uuid_,
            gacha_uuid=gacha_uuid,
            name=name,
            rarity=rarity,
            attributes=attributes,
            request_options=request_options,
        )
        return _response.data

    def health_check_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns 200 if service is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.health_check_get()
        """
        _response = self._raw_client.health_check_get(request_options=request_options)
        return _response.data

    def get_system_logs(
        self,
        *,
        service_type: typing.Optional[str] = None,
        endpoint: typing.Optional[str] = None,
        level: typing.Optional[GetSystemLogsRequestLevel] = None,
        interval: typing.Optional[int] = None,
        start_time: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Log]:
        """
        Allows to retrieve logs of the system.

        Parameters
        ----------
        service_type : typing.Optional[str]
            Name of the service whose logs are requested.

        endpoint : typing.Optional[str]
            Name of the endpoint whose logs are requested

        level : typing.Optional[GetSystemLogsRequestLevel]
            Level of criticality

        interval : typing.Optional[int]
            Number of seconds of the interval to look in

        start_time : typing.Optional[int]
            Interval starting time in Unix time (seconds since January 1, 1970).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Log]
            Latest system logs.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.get_system_logs()
        """
        _response = self._raw_client.get_system_logs(
            service_type=service_type,
            endpoint=endpoint,
            level=level,
            interval=interval,
            start_time=start_time,
            request_options=request_options,
        )
        return _response.data

    def create_pool(
        self,
        *,
        codename: typing.Optional[str] = OMIT,
        public_name: typing.Optional[str] = OMIT,
        price: typing.Optional[int] = OMIT,
        probability_common: typing.Optional[float] = OMIT,
        probability_rare: typing.Optional[float] = OMIT,
        probability_epic: typing.Optional[float] = OMIT,
        probability_legendary: typing.Optional[float] = OMIT,
        items: typing.Optional[typing.Sequence[GachaId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the creation of a pool.

        Parameters
        ----------
        codename : typing.Optional[str]
            Internal code-name for the pool.

        public_name : typing.Optional[str]
            Visible name of the pool.

        price : typing.Optional[int]
            In-game price to pull a gacha from this pool

        probability_common : typing.Optional[float]

        probability_rare : typing.Optional[float]

        probability_epic : typing.Optional[float]

        probability_legendary : typing.Optional[float]

        items : typing.Optional[typing.Sequence[GachaId]]
            List of gacha items in the pool.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.create_pool(
            codename="pool_starter",
            public_name="Starter Pool",
            price=15,
            probability_common=0.8008282,
            probability_rare=6.0274563,
            probability_epic=1.4658129,
            probability_legendary=5.962134,
            items=["items", "items"],
        )
        """
        _response = self._raw_client.create_pool(
            codename=codename,
            public_name=public_name,
            price=price,
            probability_common=probability_common,
            probability_rare=probability_rare,
            probability_epic=probability_epic,
            probability_legendary=probability_legendary,
            items=items,
            request_options=request_options,
        )
        return _response.data

    def delete_pool(self, pool_id: PoolId, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Allows the deletion of a pool.

        Parameters
        ----------
        pool_id : PoolId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.delete_pool(
            pool_id="pool_starter",
        )
        """
        _response = self._raw_client.delete_pool(pool_id, request_options=request_options)
        return _response.data

    def update_pool(
        self,
        pool_id: PoolId,
        *,
        codename: typing.Optional[str] = OMIT,
        public_name: typing.Optional[str] = OMIT,
        price: typing.Optional[int] = OMIT,
        probability_common: typing.Optional[float] = OMIT,
        probability_rare: typing.Optional[float] = OMIT,
        probability_epic: typing.Optional[float] = OMIT,
        probability_legendary: typing.Optional[float] = OMIT,
        items: typing.Optional[typing.Sequence[GachaId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the update of a pool.

        Parameters
        ----------
        pool_id : PoolId

        codename : typing.Optional[str]
            Internal code-name for the pool.

        public_name : typing.Optional[str]
            Visible name of the pool.

        price : typing.Optional[int]
            In-game price to pull a gacha from this pool

        probability_common : typing.Optional[float]

        probability_rare : typing.Optional[float]

        probability_epic : typing.Optional[float]

        probability_legendary : typing.Optional[float]

        items : typing.Optional[typing.Sequence[GachaId]]
            List of gacha items in the pool.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.update_pool(
            pool_id="pool_starter",
            codename="pool_starter",
            public_name="Starter Pool",
            price=15,
            probability_common=0.8008282,
            probability_rare=6.0274563,
            probability_epic=1.4658129,
            probability_legendary=5.962134,
            items=["items", "items"],
        )
        """
        _response = self._raw_client.update_pool(
            pool_id,
            codename=codename,
            public_name=public_name,
            price=price,
            probability_common=probability_common,
            probability_rare=probability_rare,
            probability_epic=probability_epic,
            probability_legendary=probability_legendary,
            items=items,
            request_options=request_options,
        )
        return _response.data

    def get_all_profiles(
        self, *, page_number: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserFull]:
        """
        Allows to retrieve all profiles, paginated.

        Parameters
        ----------
        page_number : typing.Optional[int]
            Page number of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserFull]
            User profile.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.get_all_profiles()
        """
        _response = self._raw_client.get_all_profiles(page_number=page_number, request_options=request_options)
        return _response.data

    def ban_profile(self, user_uuid: UserId, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Allows an admin to delete a user's profile.

        Parameters
        ----------
        user_uuid : UserId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.ban_profile(
            user_uuid="user_uuid",
        )
        """
        _response = self._raw_client.ban_profile(user_uuid, request_options=request_options)
        return _response.data

    def edit_user_profile(
        self,
        user_uuid: UserId,
        *,
        email: typing.Optional[Email] = None,
        username: typing.Optional[Username] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows an admin to edit a user's profile.

        Parameters
        ----------
        user_uuid : UserId

        email : typing.Optional[Email]

        username : typing.Optional[Username]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.admin.edit_user_profile(
            user_uuid="user_uuid",
            email="l.pantani5@studenti.unipi.it",
            username="LeoPanta01_",
        )
        """
        _response = self._raw_client.edit_user_profile(
            user_uuid, email=email, username=username, request_options=request_options
        )
        return _response.data

    def get_user_history(
        self,
        user_uuid: UserId,
        *,
        history_type: GetUserHistoryRequestHistoryType,
        page_number: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUserHistory200Response:
        """
        Allows to retrieve history of a user.

        Parameters
        ----------
        user_uuid : UserId

        history_type : GetUserHistoryRequestHistoryType
            Type of history to show.

        page_number : typing.Optional[int]
            Page number of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserHistory200Response
            User transaction history.

        Examples
        --------
        from fern.admin import GetUserHistoryRequestHistoryType

        from fern import FernApi

        client = FernApi()
        client.admin.get_user_history(
            user_uuid="user_uuid",
            history_type=GetUserHistoryRequestHistoryType.BUNDLE,
        )
        """
        _response = self._raw_client.get_user_history(
            user_uuid, history_type=history_type, page_number=page_number, request_options=request_options
        )
        return _response.data


class AsyncAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdminClient
        """
        return self._raw_client

    async def update_auction(
        self,
        auction_uuid_path_param: AuctionId,
        *,
        auction_uuid: typing.Optional[str] = OMIT,
        status: typing.Optional[AuctionStatus] = OMIT,
        inventory_item_owner_id: typing.Optional[str] = OMIT,
        inventory_item_id: typing.Optional[str] = OMIT,
        starting_price: typing.Optional[float] = OMIT,
        current_bid: typing.Optional[float] = OMIT,
        current_bidder: typing.Optional[str] = OMIT,
        end_time: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the update of an auction.

        Parameters
        ----------
        auction_uuid_path_param : AuctionId

        auction_uuid : typing.Optional[str]
            UUID of the auction.

        status : typing.Optional[AuctionStatus]

        inventory_item_owner_id : typing.Optional[str]
            UUID of user.

        inventory_item_id : typing.Optional[str]
            UUID of single item.

        starting_price : typing.Optional[float]
            Initial price set for the auction

        current_bid : typing.Optional[float]
            Current highest bid

        current_bidder : typing.Optional[str]
            UUID of user.

        end_time : typing.Optional[dt.datetime]
            When the auction ends, in UTC timestamp

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, AuctionStatus

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.update_auction(
                auction_uuid_path_param="auction_uuid",
                auction_uuid="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                status=AuctionStatus.OPEN,
                inventory_item_owner_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                inventory_item_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                starting_price=0.8008282,
                current_bid=6.0274563,
                current_bidder="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                end_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_auction(
            auction_uuid_path_param,
            auction_uuid=auction_uuid,
            status=status,
            inventory_item_owner_id=inventory_item_owner_id,
            inventory_item_id=inventory_item_id,
            starting_price=starting_price,
            current_bid=current_bid,
            current_bidder=current_bidder,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

    async def get_all_feedbacks(
        self, *, page_number: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FeedbackPreview]:
        """
        Allows to retrieve all feedbacks, paginated.

        Parameters
        ----------
        page_number : typing.Optional[int]
            Page number of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FeedbackPreview]
            Feedback Ids.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.get_all_feedbacks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_feedbacks(page_number=page_number, request_options=request_options)
        return _response.data

    async def get_feedback_info(
        self, feedback_id: FeedbackId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeedbackWithUsername:
        """
        Returns infos on a feedback.

        Parameters
        ----------
        feedback_id : FeedbackId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeedbackWithUsername
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.get_feedback_info(
                feedback_id=7,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_feedback_info(feedback_id, request_options=request_options)
        return _response.data

    async def create_gacha(
        self,
        *,
        gacha_uuid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        rarity: typing.Optional[GachaRarity] = OMIT,
        attributes: typing.Optional[GachaAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the creation of a gacha.

        Parameters
        ----------
        gacha_uuid : typing.Optional[str]
            UUID of the gacha

        name : typing.Optional[str]
            Name of the gacha

        rarity : typing.Optional[GachaRarity]

        attributes : typing.Optional[GachaAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GachaAttributes, GachaRarity

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.create_gacha(
                gacha_uuid="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                name="Tower of Gray",
                rarity=GachaRarity.RARE,
                attributes=GachaAttributes(
                    power="A",
                    speed="A",
                    durability="A",
                    precision="A",
                    range="A",
                    potential="A",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_gacha(
            gacha_uuid=gacha_uuid, name=name, rarity=rarity, attributes=attributes, request_options=request_options
        )
        return _response.data

    async def delete_gacha(
        self, gacha_uuid: GachaId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Allows the deletion of a gacha.

        Parameters
        ----------
        gacha_uuid : GachaId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.delete_gacha(
                gacha_uuid="gacha_uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_gacha(gacha_uuid, request_options=request_options)
        return _response.data

    async def update_gacha(
        self,
        gacha_uuid_: GachaId,
        *,
        gacha_uuid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        rarity: typing.Optional[GachaRarity] = OMIT,
        attributes: typing.Optional[GachaAttributes] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the update of a gacha.

        Parameters
        ----------
        gacha_uuid_ : GachaId

        gacha_uuid : typing.Optional[str]
            UUID of the gacha

        name : typing.Optional[str]
            Name of the gacha

        rarity : typing.Optional[GachaRarity]

        attributes : typing.Optional[GachaAttributes]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GachaAttributes, GachaRarity

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.update_gacha(
                gacha_uuid_="gacha_uuid",
                gacha_uuid="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
                name="Tower of Gray",
                rarity=GachaRarity.RARE,
                attributes=GachaAttributes(
                    power="A",
                    speed="A",
                    durability="A",
                    precision="A",
                    range="A",
                    potential="A",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_gacha(
            gacha_uuid_,
            gacha_uuid=gacha_uuid,
            name=name,
            rarity=rarity,
            attributes=attributes,
            request_options=request_options,
        )
        return _response.data

    async def health_check_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns 200 if service is healthy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.health_check_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.health_check_get(request_options=request_options)
        return _response.data

    async def get_system_logs(
        self,
        *,
        service_type: typing.Optional[str] = None,
        endpoint: typing.Optional[str] = None,
        level: typing.Optional[GetSystemLogsRequestLevel] = None,
        interval: typing.Optional[int] = None,
        start_time: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Log]:
        """
        Allows to retrieve logs of the system.

        Parameters
        ----------
        service_type : typing.Optional[str]
            Name of the service whose logs are requested.

        endpoint : typing.Optional[str]
            Name of the endpoint whose logs are requested

        level : typing.Optional[GetSystemLogsRequestLevel]
            Level of criticality

        interval : typing.Optional[int]
            Number of seconds of the interval to look in

        start_time : typing.Optional[int]
            Interval starting time in Unix time (seconds since January 1, 1970).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Log]
            Latest system logs.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.get_system_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system_logs(
            service_type=service_type,
            endpoint=endpoint,
            level=level,
            interval=interval,
            start_time=start_time,
            request_options=request_options,
        )
        return _response.data

    async def create_pool(
        self,
        *,
        codename: typing.Optional[str] = OMIT,
        public_name: typing.Optional[str] = OMIT,
        price: typing.Optional[int] = OMIT,
        probability_common: typing.Optional[float] = OMIT,
        probability_rare: typing.Optional[float] = OMIT,
        probability_epic: typing.Optional[float] = OMIT,
        probability_legendary: typing.Optional[float] = OMIT,
        items: typing.Optional[typing.Sequence[GachaId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the creation of a pool.

        Parameters
        ----------
        codename : typing.Optional[str]
            Internal code-name for the pool.

        public_name : typing.Optional[str]
            Visible name of the pool.

        price : typing.Optional[int]
            In-game price to pull a gacha from this pool

        probability_common : typing.Optional[float]

        probability_rare : typing.Optional[float]

        probability_epic : typing.Optional[float]

        probability_legendary : typing.Optional[float]

        items : typing.Optional[typing.Sequence[GachaId]]
            List of gacha items in the pool.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.create_pool(
                codename="pool_starter",
                public_name="Starter Pool",
                price=15,
                probability_common=0.8008282,
                probability_rare=6.0274563,
                probability_epic=1.4658129,
                probability_legendary=5.962134,
                items=["items", "items"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_pool(
            codename=codename,
            public_name=public_name,
            price=price,
            probability_common=probability_common,
            probability_rare=probability_rare,
            probability_epic=probability_epic,
            probability_legendary=probability_legendary,
            items=items,
            request_options=request_options,
        )
        return _response.data

    async def delete_pool(self, pool_id: PoolId, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Allows the deletion of a pool.

        Parameters
        ----------
        pool_id : PoolId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.delete_pool(
                pool_id="pool_starter",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_pool(pool_id, request_options=request_options)
        return _response.data

    async def update_pool(
        self,
        pool_id: PoolId,
        *,
        codename: typing.Optional[str] = OMIT,
        public_name: typing.Optional[str] = OMIT,
        price: typing.Optional[int] = OMIT,
        probability_common: typing.Optional[float] = OMIT,
        probability_rare: typing.Optional[float] = OMIT,
        probability_epic: typing.Optional[float] = OMIT,
        probability_legendary: typing.Optional[float] = OMIT,
        items: typing.Optional[typing.Sequence[GachaId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows the update of a pool.

        Parameters
        ----------
        pool_id : PoolId

        codename : typing.Optional[str]
            Internal code-name for the pool.

        public_name : typing.Optional[str]
            Visible name of the pool.

        price : typing.Optional[int]
            In-game price to pull a gacha from this pool

        probability_common : typing.Optional[float]

        probability_rare : typing.Optional[float]

        probability_epic : typing.Optional[float]

        probability_legendary : typing.Optional[float]

        items : typing.Optional[typing.Sequence[GachaId]]
            List of gacha items in the pool.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.update_pool(
                pool_id="pool_starter",
                codename="pool_starter",
                public_name="Starter Pool",
                price=15,
                probability_common=0.8008282,
                probability_rare=6.0274563,
                probability_epic=1.4658129,
                probability_legendary=5.962134,
                items=["items", "items"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_pool(
            pool_id,
            codename=codename,
            public_name=public_name,
            price=price,
            probability_common=probability_common,
            probability_rare=probability_rare,
            probability_epic=probability_epic,
            probability_legendary=probability_legendary,
            items=items,
            request_options=request_options,
        )
        return _response.data

    async def get_all_profiles(
        self, *, page_number: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserFull]:
        """
        Allows to retrieve all profiles, paginated.

        Parameters
        ----------
        page_number : typing.Optional[int]
            Page number of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserFull]
            User profile.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.get_all_profiles()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_profiles(page_number=page_number, request_options=request_options)
        return _response.data

    async def ban_profile(self, user_uuid: UserId, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Allows an admin to delete a user's profile.

        Parameters
        ----------
        user_uuid : UserId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.ban_profile(
                user_uuid="user_uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ban_profile(user_uuid, request_options=request_options)
        return _response.data

    async def edit_user_profile(
        self,
        user_uuid: UserId,
        *,
        email: typing.Optional[Email] = None,
        username: typing.Optional[Username] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Allows an admin to edit a user's profile.

        Parameters
        ----------
        user_uuid : UserId

        email : typing.Optional[Email]

        username : typing.Optional[Username]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.edit_user_profile(
                user_uuid="user_uuid",
                email="l.pantani5@studenti.unipi.it",
                username="LeoPanta01_",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_user_profile(
            user_uuid, email=email, username=username, request_options=request_options
        )
        return _response.data

    async def get_user_history(
        self,
        user_uuid: UserId,
        *,
        history_type: GetUserHistoryRequestHistoryType,
        page_number: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetUserHistory200Response:
        """
        Allows to retrieve history of a user.

        Parameters
        ----------
        user_uuid : UserId

        history_type : GetUserHistoryRequestHistoryType
            Type of history to show.

        page_number : typing.Optional[int]
            Page number of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUserHistory200Response
            User transaction history.

        Examples
        --------
        import asyncio

        from fern.admin import GetUserHistoryRequestHistoryType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.admin.get_user_history(
                user_uuid="user_uuid",
                history_type=GetUserHistoryRequestHistoryType.BUNDLE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_history(
            user_uuid, history_type=history_type, page_number=page_number, request_options=request_options
        )
        return _response.data
