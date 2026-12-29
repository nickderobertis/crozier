

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.schedule_cron_schedule_list_response import ScheduleCronScheduleListResponse
from ..types.schedule_cron_schedule_response import ScheduleCronScheduleResponse
from ..types.schedule_delivery import ScheduleDelivery
from ..types.schedule_event_list_response import ScheduleEventListResponse
from ..types.schedule_event_response import ScheduleEventResponse
from ..types.schedule_payload import SchedulePayload
from ..types.schedule_recurrence import ScheduleRecurrence
from ..types.schedule_run_list_response import ScheduleRunListResponse
from .raw_client import AsyncRawScheduleClient, RawScheduleClient
from .types.schedule_cron_write_request_status import ScheduleCronWriteRequestStatus


OMIT = typing.cast(typing.Any, ...)


class ScheduleClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawScheduleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawScheduleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawScheduleClient
        """
        return self._raw_client

    def ankole_web_schedule_controller_pause_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_pause_cron(
            agent_uid="agent_uid",
            cron_schedule_id="cron_schedule_id",
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_pause_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_create_cron(
        self,
        agent_uid: str,
        *,
        binding_name: str,
        delivery: ScheduleDelivery,
        idempotency_key: str,
        name: str,
        owner_session_id: str,
        schedule: ScheduleRecurrence,
        payload: typing.Optional[SchedulePayload] = OMIT,
        status: typing.Optional[ScheduleCronWriteRequestStatus] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str

        delivery : ScheduleDelivery

        idempotency_key : str

        name : str

        owner_session_id : str
            Conversation session that manages this schedule. Fires run in the derived execution session `cron:<schedule_id>`.

        schedule : ScheduleRecurrence

        payload : typing.Optional[SchedulePayload]

        status : typing.Optional[ScheduleCronWriteRequestStatus]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        from fern import (
            FernApi,
            ScheduleDelivery,
            ScheduleDeliveryTarget,
            ScheduleRecurrence,
            ScheduleRecurrenceKind,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_create_cron(
            agent_uid="agent_uid",
            binding_name="binding_name",
            delivery=ScheduleDelivery(
                targets=[
                    ScheduleDeliveryTarget(
                        binding_name="binding_name",
                        signal_channel_id="signal_channel_id",
                    )
                ],
            ),
            idempotency_key="idempotency_key",
            name="name",
            owner_session_id="owner_session_id",
            schedule=ScheduleRecurrence(
                kind=ScheduleRecurrenceKind.CRON,
            ),
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_create_cron(
            agent_uid,
            binding_name=binding_name,
            delivery=delivery,
            idempotency_key=idempotency_key,
            name=name,
            owner_session_id=owner_session_id,
            schedule=schedule,
            payload=payload,
            status=status,
            timezone=timezone,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_schedule_controller_cancel_checkback(
        self, agent_uid: str, scheduled_event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleEventResponse:
        """
        Parameters
        ----------
        agent_uid : str


        scheduled_event_id : int


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleEventResponse
            Scheduled event

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_cancel_checkback(
            agent_uid="agent_uid",
            scheduled_event_id=1,
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_cancel_checkback(
            agent_uid, scheduled_event_id, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_index_checkbacks(
        self,
        *,
        agent: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleEventListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleEventListResponse
            Scheduled events

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_index_checkbacks()
        """
        _response = self._raw_client.ankole_web_schedule_controller_index_checkbacks(
            agent=agent, limit=limit, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_resume_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_resume_cron(
            agent_uid="agent_uid",
            cron_schedule_id="cron_schedule_id",
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_resume_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_index_cron(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleListResponse
            Cron schedules

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_index_cron()
        """
        _response = self._raw_client.ankole_web_schedule_controller_index_cron(
            agent=agent, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_show_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_show_cron(
            agent_uid="agent_uid",
            cron_schedule_id="cron_schedule_id",
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_show_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_remove_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_remove_cron(
            agent_uid="agent_uid",
            cron_schedule_id="cron_schedule_id",
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_remove_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_update_cron(
        self,
        agent_uid: str,
        cron_schedule_id: str,
        *,
        delivery: typing.Optional[ScheduleDelivery] = OMIT,
        name: typing.Optional[str] = OMIT,
        payload: typing.Optional[SchedulePayload] = OMIT,
        schedule: typing.Optional[ScheduleRecurrence] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        delivery : typing.Optional[ScheduleDelivery]

        name : typing.Optional[str]

        payload : typing.Optional[SchedulePayload]

        schedule : typing.Optional[ScheduleRecurrence]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_update_cron(
            agent_uid="agent_uid",
            cron_schedule_id="cron_schedule_id",
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_update_cron(
            agent_uid,
            cron_schedule_id,
            delivery=delivery,
            name=name,
            payload=payload,
            schedule=schedule,
            timezone=timezone,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_schedule_controller_cron_runs(
        self,
        agent_uid: str,
        cron_schedule_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleRunListResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleRunListResponse
            Schedule runs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_cron_runs(
            agent_uid="agent_uid",
            cron_schedule_id="cron_schedule_id",
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_cron_runs(
            agent_uid, cron_schedule_id, limit=limit, request_options=request_options
        )
        return _response.data

    def ankole_web_schedule_controller_run_cron(
        self,
        agent_uid: str,
        cron_schedule_id: str,
        *,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleEventResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        idempotency_key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleEventResponse
            Scheduled event

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedule.ankole_web_schedule_controller_run_cron(
            agent_uid="agent_uid",
            cron_schedule_id="cron_schedule_id",
            idempotency_key="Idempotency-Key",
        )
        """
        _response = self._raw_client.ankole_web_schedule_controller_run_cron(
            agent_uid, cron_schedule_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data


class AsyncScheduleClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawScheduleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawScheduleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawScheduleClient
        """
        return self._raw_client

    async def ankole_web_schedule_controller_pause_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_pause_cron(
                agent_uid="agent_uid",
                cron_schedule_id="cron_schedule_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_pause_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_create_cron(
        self,
        agent_uid: str,
        *,
        binding_name: str,
        delivery: ScheduleDelivery,
        idempotency_key: str,
        name: str,
        owner_session_id: str,
        schedule: ScheduleRecurrence,
        payload: typing.Optional[SchedulePayload] = OMIT,
        status: typing.Optional[ScheduleCronWriteRequestStatus] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str

        delivery : ScheduleDelivery

        idempotency_key : str

        name : str

        owner_session_id : str
            Conversation session that manages this schedule. Fires run in the derived execution session `cron:<schedule_id>`.

        schedule : ScheduleRecurrence

        payload : typing.Optional[SchedulePayload]

        status : typing.Optional[ScheduleCronWriteRequestStatus]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ScheduleDelivery,
            ScheduleDeliveryTarget,
            ScheduleRecurrence,
            ScheduleRecurrenceKind,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_create_cron(
                agent_uid="agent_uid",
                binding_name="binding_name",
                delivery=ScheduleDelivery(
                    targets=[
                        ScheduleDeliveryTarget(
                            binding_name="binding_name",
                            signal_channel_id="signal_channel_id",
                        )
                    ],
                ),
                idempotency_key="idempotency_key",
                name="name",
                owner_session_id="owner_session_id",
                schedule=ScheduleRecurrence(
                    kind=ScheduleRecurrenceKind.CRON,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_create_cron(
            agent_uid,
            binding_name=binding_name,
            delivery=delivery,
            idempotency_key=idempotency_key,
            name=name,
            owner_session_id=owner_session_id,
            schedule=schedule,
            payload=payload,
            status=status,
            timezone=timezone,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_schedule_controller_cancel_checkback(
        self, agent_uid: str, scheduled_event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleEventResponse:
        """
        Parameters
        ----------
        agent_uid : str


        scheduled_event_id : int


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleEventResponse
            Scheduled event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_cancel_checkback(
                agent_uid="agent_uid",
                scheduled_event_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_cancel_checkback(
            agent_uid, scheduled_event_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_index_checkbacks(
        self,
        *,
        agent: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleEventListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleEventListResponse
            Scheduled events

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_index_checkbacks()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_index_checkbacks(
            agent=agent, limit=limit, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_resume_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_resume_cron(
                agent_uid="agent_uid",
                cron_schedule_id="cron_schedule_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_resume_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_index_cron(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleListResponse
            Cron schedules

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_index_cron()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_index_cron(
            agent=agent, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_show_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_show_cron(
                agent_uid="agent_uid",
                cron_schedule_id="cron_schedule_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_show_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_remove_cron(
        self, agent_uid: str, cron_schedule_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_remove_cron(
                agent_uid="agent_uid",
                cron_schedule_id="cron_schedule_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_remove_cron(
            agent_uid, cron_schedule_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_update_cron(
        self,
        agent_uid: str,
        cron_schedule_id: str,
        *,
        delivery: typing.Optional[ScheduleDelivery] = OMIT,
        name: typing.Optional[str] = OMIT,
        payload: typing.Optional[SchedulePayload] = OMIT,
        schedule: typing.Optional[ScheduleRecurrence] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleCronScheduleResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        delivery : typing.Optional[ScheduleDelivery]

        name : typing.Optional[str]

        payload : typing.Optional[SchedulePayload]

        schedule : typing.Optional[ScheduleRecurrence]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleCronScheduleResponse
            Cron schedule

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_update_cron(
                agent_uid="agent_uid",
                cron_schedule_id="cron_schedule_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_update_cron(
            agent_uid,
            cron_schedule_id,
            delivery=delivery,
            name=name,
            payload=payload,
            schedule=schedule,
            timezone=timezone,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_schedule_controller_cron_runs(
        self,
        agent_uid: str,
        cron_schedule_id: str,
        *,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleRunListResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleRunListResponse
            Schedule runs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_cron_runs(
                agent_uid="agent_uid",
                cron_schedule_id="cron_schedule_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_cron_runs(
            agent_uid, cron_schedule_id, limit=limit, request_options=request_options
        )
        return _response.data

    async def ankole_web_schedule_controller_run_cron(
        self,
        agent_uid: str,
        cron_schedule_id: str,
        *,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScheduleEventResponse:
        """
        Parameters
        ----------
        agent_uid : str


        cron_schedule_id : str


        idempotency_key : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScheduleEventResponse
            Scheduled event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedule.ankole_web_schedule_controller_run_cron(
                agent_uid="agent_uid",
                cron_schedule_id="cron_schedule_id",
                idempotency_key="Idempotency-Key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_schedule_controller_run_cron(
            agent_uid, cron_schedule_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data
