

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAlertsClient, RawAlertsClient
from .types.get_alerts_alert_id_response import GetAlertsAlertIdResponse
from .types.get_alerts_request_sort import GetAlertsRequestSort
from .types.get_alerts_response import GetAlertsResponse
from .types.patch_alerts_alert_id_response import PatchAlertsAlertIdResponse
from .types.post_alerts_mark_all_response import PostAlertsMarkAllResponse


OMIT = typing.cast(typing.Any, ...)


class AlertsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAlertsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAlertsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAlertsClient
        """
        return self._raw_client

    def list_alerts(
        self,
        *,
        sort: typing.Optional[GetAlertsRequestSort] = None,
        cursor: typing.Optional[int] = None,
        message_id: typing.Optional[int] = None,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAlertsResponse:
        """
        Parameters
        ----------
        sort : typing.Optional[GetAlertsRequestSort]

        cursor : typing.Optional[int]

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAlertsResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.list_alerts()
        """
        _response = self._raw_client.list_alerts(
            sort=sort,
            cursor=cursor,
            message_id=message_id,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            interceptor_id=interceptor_id,
            request_options=request_options,
        )
        return _response.data

    def get_alert(
        self, alert_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAlertsAlertIdResponse:
        """
        Parameters
        ----------
        alert_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAlertsAlertIdResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.get_alert(
            alert_id=1,
        )
        """
        _response = self._raw_client.get_alert(alert_id, request_options=request_options)
        return _response.data

    def mark_alert_seen_unseen(
        self, alert_id: int, *, seen: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PatchAlertsAlertIdResponse:
        """
        Parameters
        ----------
        alert_id : int

        seen : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchAlertsAlertIdResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.mark_alert_seen_unseen(
            alert_id=1,
            seen=True,
        )
        """
        _response = self._raw_client.mark_alert_seen_unseen(alert_id, seen=seen, request_options=request_options)
        return _response.data

    def mark_all_alerts_matching_optional_filters(
        self,
        *,
        seen: bool,
        message_id: typing.Optional[int] = OMIT,
        policy_id: typing.Optional[int] = OMIT,
        condition_name: typing.Optional[str] = OMIT,
        severity: typing.Optional[int] = OMIT,
        start_time: typing.Optional[dt.datetime] = OMIT,
        end_time: typing.Optional[dt.datetime] = OMIT,
        payload_source: typing.Optional[str] = OMIT,
        payload_tool_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostAlertsMarkAllResponse:
        """
        Parameters
        ----------
        seen : bool

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAlertsMarkAllResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.mark_all_alerts_matching_optional_filters(
            seen=True,
        )
        """
        _response = self._raw_client.mark_all_alerts_matching_optional_filters(
            seen=seen,
            message_id=message_id,
            policy_id=policy_id,
            condition_name=condition_name,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            request_options=request_options,
        )
        return _response.data


class AsyncAlertsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAlertsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAlertsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAlertsClient
        """
        return self._raw_client

    async def list_alerts(
        self,
        *,
        sort: typing.Optional[GetAlertsRequestSort] = None,
        cursor: typing.Optional[int] = None,
        message_id: typing.Optional[int] = None,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetAlertsResponse:
        """
        Parameters
        ----------
        sort : typing.Optional[GetAlertsRequestSort]

        cursor : typing.Optional[int]

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAlertsResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.list_alerts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_alerts(
            sort=sort,
            cursor=cursor,
            message_id=message_id,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            interceptor_id=interceptor_id,
            request_options=request_options,
        )
        return _response.data

    async def get_alert(
        self, alert_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAlertsAlertIdResponse:
        """
        Parameters
        ----------
        alert_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAlertsAlertIdResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.get_alert(
                alert_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alert(alert_id, request_options=request_options)
        return _response.data

    async def mark_alert_seen_unseen(
        self, alert_id: int, *, seen: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PatchAlertsAlertIdResponse:
        """
        Parameters
        ----------
        alert_id : int

        seen : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchAlertsAlertIdResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.mark_alert_seen_unseen(
                alert_id=1,
                seen=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_alert_seen_unseen(alert_id, seen=seen, request_options=request_options)
        return _response.data

    async def mark_all_alerts_matching_optional_filters(
        self,
        *,
        seen: bool,
        message_id: typing.Optional[int] = OMIT,
        policy_id: typing.Optional[int] = OMIT,
        condition_name: typing.Optional[str] = OMIT,
        severity: typing.Optional[int] = OMIT,
        start_time: typing.Optional[dt.datetime] = OMIT,
        end_time: typing.Optional[dt.datetime] = OMIT,
        payload_source: typing.Optional[str] = OMIT,
        payload_tool_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostAlertsMarkAllResponse:
        """
        Parameters
        ----------
        seen : bool

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostAlertsMarkAllResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.mark_all_alerts_matching_optional_filters(
                seen=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_all_alerts_matching_optional_filters(
            seen=seen,
            message_id=message_id,
            policy_id=policy_id,
            condition_name=condition_name,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            request_options=request_options,
        )
        return _response.data
