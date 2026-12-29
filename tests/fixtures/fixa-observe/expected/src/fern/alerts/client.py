

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.alert_with_details import AlertWithDetails
from ..types.alert_with_details_details import AlertWithDetailsDetails
from ..types.alert_with_details_type import AlertWithDetailsType
from .raw_client import AsyncRawAlertsClient, RawAlertsClient
from .types.create_alert_details import CreateAlertDetails
from .types.create_alert_response import CreateAlertResponse
from .types.create_alert_type import CreateAlertType
from .types.delete_alert_response import DeleteAlertResponse
from .types.list_alerts_response import ListAlertsResponse
from .types.update_alert_response import UpdateAlertResponse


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

    def list_alerts(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListAlertsResponse:
        """
        Get all alerts for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAlertsResponse
            Alerts retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.list_alerts()
        """
        _response = self._raw_client.list_alerts(request_options=request_options)
        return _response.data

    def get_alert(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AlertWithDetails:
        """
        Get an existing alert

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertWithDetails
            Alert retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.get_alert(
            id="id",
        )
        """
        _response = self._raw_client.get_alert(id, request_options=request_options)
        return _response.data

    def update_alert(
        self,
        id_: str,
        *,
        id: str,
        type: AlertWithDetailsType,
        details: AlertWithDetailsDetails,
        saved_search_id: str,
        slack_names: typing.Sequence[str],
        owner_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateAlertResponse:
        """
        Update an existing alert

        Parameters
        ----------
        id_ : str

        id : str
            Unique identifier for the alert

        type : AlertWithDetailsType

        details : AlertWithDetailsDetails

        saved_search_id : str
            ID of the associated saved search

        slack_names : typing.Sequence[str]
            Slack usernames to notify

        owner_id : str
            ID of the alert owner

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateAlertResponse
            Alert updated successfully

        Examples
        --------
        import datetime

        from fern import (
            AlertWithDetailsType,
            FernApi,
            LatencyAlertDetails,
            LatencyAlertDetailsCooldownPeriod,
            LatencyAlertDetailsLookbackPeriod,
            LatencyAlertDetailsPercentile,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.update_alert(
            id_="id",
            id="id",
            type=AlertWithDetailsType.LATENCY,
            details=LatencyAlertDetails(
                lookback_period=LatencyAlertDetailsLookbackPeriod(
                    label="label",
                    value=1.1,
                ),
                cooldown_period=LatencyAlertDetailsCooldownPeriod(
                    label="label",
                    value=1.1,
                ),
                last_alerted=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                percentile=LatencyAlertDetailsPercentile.P50,
                threshold=1.1,
            ),
            saved_search_id="savedSearchId",
            slack_names=["slackNames"],
            owner_id="ownerId",
        )
        """
        _response = self._raw_client.update_alert(
            id_,
            id=id,
            type=type,
            details=details,
            saved_search_id=saved_search_id,
            slack_names=slack_names,
            owner_id=owner_id,
            request_options=request_options,
        )
        return _response.data

    def delete_alert(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DeleteAlertResponse:
        """
        Delete an alert

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAlertResponse
            Alert deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.delete_alert(
            id="id",
        )
        """
        _response = self._raw_client.delete_alert(id, request_options=request_options)
        return _response.data

    def create_alert(
        self,
        saved_search_id: str,
        *,
        type: CreateAlertType,
        details: CreateAlertDetails,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAlertResponse:
        """
        Create a new alert for a saved search

        Parameters
        ----------
        saved_search_id : str
            ID of the saved search. If not provided, will use default saved search.

        type : CreateAlertType
            Type of alert

        details : CreateAlertDetails

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAlertResponse
            Alert created successfully

        Examples
        --------
        import datetime

        from fern.alerts import CreateAlertType

        from fern import (
            FernApi,
            LatencyAlertDetails,
            LatencyAlertDetailsCooldownPeriod,
            LatencyAlertDetailsLookbackPeriod,
            LatencyAlertDetailsPercentile,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.create_alert(
            saved_search_id="savedSearchId",
            type=CreateAlertType.LATENCY,
            details=LatencyAlertDetails(
                lookback_period=LatencyAlertDetailsLookbackPeriod(
                    label="label",
                    value=1.1,
                ),
                cooldown_period=LatencyAlertDetailsCooldownPeriod(
                    label="label",
                    value=1.1,
                ),
                last_alerted=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                percentile=LatencyAlertDetailsPercentile.P50,
                threshold=1.1,
            ),
        )
        """
        _response = self._raw_client.create_alert(
            saved_search_id, type=type, details=details, request_options=request_options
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

    async def list_alerts(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListAlertsResponse:
        """
        Get all alerts for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAlertsResponse
            Alerts retrieved successfully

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
        _response = await self._raw_client.list_alerts(request_options=request_options)
        return _response.data

    async def get_alert(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AlertWithDetails:
        """
        Get an existing alert

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertWithDetails
            Alert retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.get_alert(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alert(id, request_options=request_options)
        return _response.data

    async def update_alert(
        self,
        id_: str,
        *,
        id: str,
        type: AlertWithDetailsType,
        details: AlertWithDetailsDetails,
        saved_search_id: str,
        slack_names: typing.Sequence[str],
        owner_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateAlertResponse:
        """
        Update an existing alert

        Parameters
        ----------
        id_ : str

        id : str
            Unique identifier for the alert

        type : AlertWithDetailsType

        details : AlertWithDetailsDetails

        saved_search_id : str
            ID of the associated saved search

        slack_names : typing.Sequence[str]
            Slack usernames to notify

        owner_id : str
            ID of the alert owner

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateAlertResponse
            Alert updated successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AlertWithDetailsType,
            AsyncFernApi,
            LatencyAlertDetails,
            LatencyAlertDetailsCooldownPeriod,
            LatencyAlertDetailsLookbackPeriod,
            LatencyAlertDetailsPercentile,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.update_alert(
                id_="id",
                id="id",
                type=AlertWithDetailsType.LATENCY,
                details=LatencyAlertDetails(
                    lookback_period=LatencyAlertDetailsLookbackPeriod(
                        label="label",
                        value=1.1,
                    ),
                    cooldown_period=LatencyAlertDetailsCooldownPeriod(
                        label="label",
                        value=1.1,
                    ),
                    last_alerted=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    percentile=LatencyAlertDetailsPercentile.P50,
                    threshold=1.1,
                ),
                saved_search_id="savedSearchId",
                slack_names=["slackNames"],
                owner_id="ownerId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_alert(
            id_,
            id=id,
            type=type,
            details=details,
            saved_search_id=saved_search_id,
            slack_names=slack_names,
            owner_id=owner_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_alert(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAlertResponse:
        """
        Delete an alert

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAlertResponse
            Alert deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.delete_alert(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_alert(id, request_options=request_options)
        return _response.data

    async def create_alert(
        self,
        saved_search_id: str,
        *,
        type: CreateAlertType,
        details: CreateAlertDetails,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAlertResponse:
        """
        Create a new alert for a saved search

        Parameters
        ----------
        saved_search_id : str
            ID of the saved search. If not provided, will use default saved search.

        type : CreateAlertType
            Type of alert

        details : CreateAlertDetails

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAlertResponse
            Alert created successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern.alerts import CreateAlertType

        from fern import (
            AsyncFernApi,
            LatencyAlertDetails,
            LatencyAlertDetailsCooldownPeriod,
            LatencyAlertDetailsLookbackPeriod,
            LatencyAlertDetailsPercentile,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.create_alert(
                saved_search_id="savedSearchId",
                type=CreateAlertType.LATENCY,
                details=LatencyAlertDetails(
                    lookback_period=LatencyAlertDetailsLookbackPeriod(
                        label="label",
                        value=1.1,
                    ),
                    cooldown_period=LatencyAlertDetailsCooldownPeriod(
                        label="label",
                        value=1.1,
                    ),
                    last_alerted=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    percentile=LatencyAlertDetailsPercentile.P50,
                    threshold=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_alert(
            saved_search_id, type=type, details=details, request_options=request_options
        )
        return _response.data
