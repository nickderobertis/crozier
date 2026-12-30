

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawTimersClient, RawTimersClient
from .types.get_api_v2timers_id_response import GetApiV2TimersIdResponse
from .types.get_api_v2timers_properties_response import GetApiV2TimersPropertiesResponse
from .types.post_api_v2timers_request_action import PostApiV2TimersRequestAction
from .types.post_api_v2timers_request_pre_actions_item import PostApiV2TimersRequestPreActionsItem
from .types.put_api_v2timers_id_action_request_action import PutApiV2TimersIdActionRequestAction
from .types.put_api_v2timers_id_request_action import PutApiV2TimersIdRequestAction
from .types.put_api_v2timers_id_request_pre_actions_item import PutApiV2TimersIdRequestPreActionsItem


OMIT = typing.cast(typing.Any, ...)


class TimersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimersClient
        """
        return self._raw_client

    def get_all_timers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.timers.get_all_timers()
        """
        _response = self._raw_client.get_all_timers(request_options=request_options)
        return _response.data

    def add_new_timer(
        self,
        *,
        enabled: bool,
        dow: typing.Sequence[float],
        hour: float,
        minute: float,
        action: PostApiV2TimersRequestAction,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        pre_actions: typing.Optional[typing.Sequence[PostApiV2TimersRequestPreActionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        dow : typing.Sequence[float]
            Day of Week
            Sunday = 0, Monday = 1, ... Saturday = 6

        hour : float

        minute : float

        action : PostApiV2TimersRequestAction

        id : typing.Optional[str]

        label : typing.Optional[str]
            An optional user-defined label for the timer

        pre_actions : typing.Optional[typing.Sequence[PostApiV2TimersRequestPreActionsItem]]
            Actions to run before the main action (e.g. set fan speed to x)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.timers import (
            PostApiV2TimersRequestAction,
            PostApiV2TimersRequestActionType,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.timers.add_new_timer(
            enabled=True,
            dow=[1.0],
            hour=9.0,
            minute=0.0,
            action=PostApiV2TimersRequestAction(
                type=PostApiV2TimersRequestActionType.FULL_CLEANUP,
            ),
        )
        """
        _response = self._raw_client.add_new_timer(
            enabled=enabled,
            dow=dow,
            hour=hour,
            minute=minute,
            action=action,
            id=id,
            label=label,
            pre_actions=pre_actions,
            request_options=request_options,
        )
        return _response.data

    def get_timer_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2TimersIdResponse:
        """
        Parameters
        ----------
        id : str
            Timer UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2TimersIdResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.timers.get_timer_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_timer_by_id(id, request_options=request_options)
        return _response.data

    def edit_existing_timer_by_id(
        self,
        id_path_param: str,
        *,
        enabled: bool,
        dow: typing.Sequence[float],
        hour: float,
        minute: float,
        action: PutApiV2TimersIdRequestAction,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        pre_actions: typing.Optional[typing.Sequence[PutApiV2TimersIdRequestPreActionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : str
            Timer UUID

        enabled : bool

        dow : typing.Sequence[float]
            Day of Week
            Sunday = 0, Monday = 1, ... Saturday = 6

        hour : float

        minute : float

        action : PutApiV2TimersIdRequestAction

        id : typing.Optional[str]

        label : typing.Optional[str]
            An optional user-defined label for the timer

        pre_actions : typing.Optional[typing.Sequence[PutApiV2TimersIdRequestPreActionsItem]]
            Actions to run before the main action (e.g. set fan speed to x)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.timers import PutApiV2TimersIdRequestAction

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.timers.edit_existing_timer_by_id(
            id_path_param="id",
            enabled=True,
            dow=[1.1],
            hour=1.1,
            minute=1.1,
            action=PutApiV2TimersIdRequestAction(),
        )
        """
        _response = self._raw_client.edit_existing_timer_by_id(
            id_path_param,
            enabled=enabled,
            dow=dow,
            hour=hour,
            minute=minute,
            action=action,
            id=id,
            label=label,
            pre_actions=pre_actions,
            request_options=request_options,
        )
        return _response.data

    def delete_timer_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str
            Timer UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.timers.delete_timer_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_timer_by_id(id, request_options=request_options)
        return _response.data

    def execute_an_action_on_an_existing_timer(
        self,
        id: str,
        *,
        action: typing.Optional[PutApiV2TimersIdActionRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Timer UUID

        action : typing.Optional[PutApiV2TimersIdActionRequestAction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.timers.execute_an_action_on_an_existing_timer(
            id="id",
        )
        """
        _response = self._raw_client.execute_an_action_on_an_existing_timer(
            id, action=action, request_options=request_options
        )
        return _response.data

    def get_various_timer_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2TimersPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2TimersPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.timers.get_various_timer_related_properties()
        """
        _response = self._raw_client.get_various_timer_related_properties(request_options=request_options)
        return _response.data


class AsyncTimersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimersClient
        """
        return self._raw_client

    async def get_all_timers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.timers.get_all_timers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_timers(request_options=request_options)
        return _response.data

    async def add_new_timer(
        self,
        *,
        enabled: bool,
        dow: typing.Sequence[float],
        hour: float,
        minute: float,
        action: PostApiV2TimersRequestAction,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        pre_actions: typing.Optional[typing.Sequence[PostApiV2TimersRequestPreActionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        enabled : bool

        dow : typing.Sequence[float]
            Day of Week
            Sunday = 0, Monday = 1, ... Saturday = 6

        hour : float

        minute : float

        action : PostApiV2TimersRequestAction

        id : typing.Optional[str]

        label : typing.Optional[str]
            An optional user-defined label for the timer

        pre_actions : typing.Optional[typing.Sequence[PostApiV2TimersRequestPreActionsItem]]
            Actions to run before the main action (e.g. set fan speed to x)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.timers import (
            PostApiV2TimersRequestAction,
            PostApiV2TimersRequestActionType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.timers.add_new_timer(
                enabled=True,
                dow=[1.0],
                hour=9.0,
                minute=0.0,
                action=PostApiV2TimersRequestAction(
                    type=PostApiV2TimersRequestActionType.FULL_CLEANUP,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_new_timer(
            enabled=enabled,
            dow=dow,
            hour=hour,
            minute=minute,
            action=action,
            id=id,
            label=label,
            pre_actions=pre_actions,
            request_options=request_options,
        )
        return _response.data

    async def get_timer_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2TimersIdResponse:
        """
        Parameters
        ----------
        id : str
            Timer UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2TimersIdResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.timers.get_timer_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_timer_by_id(id, request_options=request_options)
        return _response.data

    async def edit_existing_timer_by_id(
        self,
        id_path_param: str,
        *,
        enabled: bool,
        dow: typing.Sequence[float],
        hour: float,
        minute: float,
        action: PutApiV2TimersIdRequestAction,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        pre_actions: typing.Optional[typing.Sequence[PutApiV2TimersIdRequestPreActionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : str
            Timer UUID

        enabled : bool

        dow : typing.Sequence[float]
            Day of Week
            Sunday = 0, Monday = 1, ... Saturday = 6

        hour : float

        minute : float

        action : PutApiV2TimersIdRequestAction

        id : typing.Optional[str]

        label : typing.Optional[str]
            An optional user-defined label for the timer

        pre_actions : typing.Optional[typing.Sequence[PutApiV2TimersIdRequestPreActionsItem]]
            Actions to run before the main action (e.g. set fan speed to x)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.timers import PutApiV2TimersIdRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.timers.edit_existing_timer_by_id(
                id_path_param="id",
                enabled=True,
                dow=[1.1],
                hour=1.1,
                minute=1.1,
                action=PutApiV2TimersIdRequestAction(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_existing_timer_by_id(
            id_path_param,
            enabled=enabled,
            dow=dow,
            hour=hour,
            minute=minute,
            action=action,
            id=id,
            label=label,
            pre_actions=pre_actions,
            request_options=request_options,
        )
        return _response.data

    async def delete_timer_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str
            Timer UUID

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.timers.delete_timer_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_timer_by_id(id, request_options=request_options)
        return _response.data

    async def execute_an_action_on_an_existing_timer(
        self,
        id: str,
        *,
        action: typing.Optional[PutApiV2TimersIdActionRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Timer UUID

        action : typing.Optional[PutApiV2TimersIdActionRequestAction]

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.timers.execute_an_action_on_an_existing_timer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_an_action_on_an_existing_timer(
            id, action=action, request_options=request_options
        )
        return _response.data

    async def get_various_timer_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2TimersPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2TimersPropertiesResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.timers.get_various_timer_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_timer_related_properties(request_options=request_options)
        return _response.data
