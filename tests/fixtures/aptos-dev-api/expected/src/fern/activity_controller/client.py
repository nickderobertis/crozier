

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.activities import Activities
from ..types.activity_sort import ActivitySort
from ..types.address import Address
from ..types.user_activity_type import UserActivityType
from .raw_client import AsyncRawActivityControllerClient, RawActivityControllerClient


class ActivityControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActivityControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActivityControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActivityControllerClient
        """
        return self._raw_client

    def get_activities_by_user(
        self,
        *,
        type: typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]] = None,
        user: typing.Optional[typing.Union[Address, typing.Sequence[Address]]] = None,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[ActivitySort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Activities:
        """
        Returns activities by user

        Parameters
        ----------
        type : typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]]
            Activity type

        user : typing.Optional[typing.Union[Address, typing.Sequence[Address]]]
            Addresses of the users

        from_ : typing.Optional[dt.datetime]
            Lower time border of data

        to : typing.Optional[dt.datetime]
            Upper time border of data

        size : typing.Optional[int]
            The number of items to return

        sort : typing.Optional[ActivitySort]
            Sorting by data update time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Activities
            OK

        Examples
        --------
        from fern import FernApi, UserActivityType

        client = FernApi()
        client.activity_controller.get_activities_by_user(
            type=[UserActivityType.TRANSFER_FROM],
            user=["user"],
        )
        """
        _response = self._raw_client.get_activities_by_user(
            type=type, user=user, from_=from_, to=to, size=size, sort=sort, request_options=request_options
        )
        return _response.data


class AsyncActivityControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActivityControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActivityControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActivityControllerClient
        """
        return self._raw_client

    async def get_activities_by_user(
        self,
        *,
        type: typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]] = None,
        user: typing.Optional[typing.Union[Address, typing.Sequence[Address]]] = None,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        size: typing.Optional[int] = None,
        sort: typing.Optional[ActivitySort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Activities:
        """
        Returns activities by user

        Parameters
        ----------
        type : typing.Optional[typing.Union[UserActivityType, typing.Sequence[UserActivityType]]]
            Activity type

        user : typing.Optional[typing.Union[Address, typing.Sequence[Address]]]
            Addresses of the users

        from_ : typing.Optional[dt.datetime]
            Lower time border of data

        to : typing.Optional[dt.datetime]
            Upper time border of data

        size : typing.Optional[int]
            The number of items to return

        sort : typing.Optional[ActivitySort]
            Sorting by data update time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Activities
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UserActivityType

        client = AsyncFernApi()


        async def main() -> None:
            await client.activity_controller.get_activities_by_user(
                type=[UserActivityType.TRANSFER_FROM],
                user=["user"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_activities_by_user(
            type=type, user=user, from_=from_, to=to, size=size, sort=sort, request_options=request_options
        )
        return _response.data
