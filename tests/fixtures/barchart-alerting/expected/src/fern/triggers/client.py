

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.trigger import Trigger
from .raw_client import AsyncRawTriggersClient, RawTriggersClient


OMIT = typing.cast(typing.Any, ...)


class TriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTriggersClient
        """
        return self._raw_client

    def retrieve_an_alert_trigger_status(
        self, alert_id: str, trigger_date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Trigger]:
        """
        Retrieves a single alert trigger status.

        Parameters
        ----------
        alert_id : str
            The alert identifier

        trigger_date : str
            The timestamp of the alert trigger.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Trigger]
            A JSON document containing an array of alert trigger status objects. The array will contain zero or one items.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.retrieve_an_alert_trigger_status(
            alert_id=" 10afba84-5373-4df9-9af8-2baf64b6dd87",
            trigger_date="1722202540306",
        )
        """
        _response = self._raw_client.retrieve_an_alert_trigger_status(
            alert_id, trigger_date, request_options=request_options
        )
        return _response.data

    def updates_an_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Trigger:
        """
        Updates specific alert trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Trigger
            A JSON document, conforming to the alert trigger status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.updates_an_alert_trigger_statuses(
            alert_system="barchart.com",
            user_id="barchart-test-user",
        )
        """
        _response = self._raw_client.updates_an_alert_trigger_statuses(
            alert_system, user_id, trigger_status=trigger_status, request_options=request_options
        )
        return _response.data

    def retrieve_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_date: typing.Optional[str] = None,
        trigger_status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Trigger]:
        """
        Retrieves a list of alerts trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_date : typing.Optional[str]
            Gets alert trigger statuses after this date

        trigger_status : typing.Optional[str]
            Gets triggers with this status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Trigger]
            A JSON document containing an array of alert trigger statuses

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.retrieve_alert_trigger_statuses(
            alert_system="barchart.com",
            user_id="barchart-test-user",
            trigger_date="1605874379489",
            trigger_status="Read",
        )
        """
        _response = self._raw_client.retrieve_alert_trigger_statuses(
            alert_system,
            user_id,
            trigger_date=trigger_date,
            trigger_status=trigger_status,
            request_options=request_options,
        )
        return _response.data


class AsyncTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTriggersClient
        """
        return self._raw_client

    async def retrieve_an_alert_trigger_status(
        self, alert_id: str, trigger_date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Trigger]:
        """
        Retrieves a single alert trigger status.

        Parameters
        ----------
        alert_id : str
            The alert identifier

        trigger_date : str
            The timestamp of the alert trigger.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Trigger]
            A JSON document containing an array of alert trigger status objects. The array will contain zero or one items.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.retrieve_an_alert_trigger_status(
                alert_id=" 10afba84-5373-4df9-9af8-2baf64b6dd87",
                trigger_date="1722202540306",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_an_alert_trigger_status(
            alert_id, trigger_date, request_options=request_options
        )
        return _response.data

    async def updates_an_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Trigger:
        """
        Updates specific alert trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Trigger
            A JSON document, conforming to the alert trigger status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.updates_an_alert_trigger_statuses(
                alert_system="barchart.com",
                user_id="barchart-test-user",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updates_an_alert_trigger_statuses(
            alert_system, user_id, trigger_status=trigger_status, request_options=request_options
        )
        return _response.data

    async def retrieve_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_date: typing.Optional[str] = None,
        trigger_status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Trigger]:
        """
        Retrieves a list of alerts trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_date : typing.Optional[str]
            Gets alert trigger statuses after this date

        trigger_status : typing.Optional[str]
            Gets triggers with this status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Trigger]
            A JSON document containing an array of alert trigger statuses

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.retrieve_alert_trigger_statuses(
                alert_system="barchart.com",
                user_id="barchart-test-user",
                trigger_date="1605874379489",
                trigger_status="Read",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_alert_trigger_statuses(
            alert_system,
            user_id,
            trigger_date=trigger_date,
            trigger_status=trigger_status,
            request_options=request_options,
        )
        return _response.data
