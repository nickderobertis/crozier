

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.alert import Alert
from .raw_client import AsyncRawAlertsClient, RawAlertsClient
from .types.post_alerts_request_conditions_item import PostAlertsRequestConditionsItem
from .types.post_alerts_request_publishers_item import PostAlertsRequestPublishersItem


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

    def create_alert(
        self,
        *,
        user_id: str,
        alert_system: str,
        conditions: typing.Sequence[PostAlertsRequestConditionsItem],
        name: typing.Optional[str] = OMIT,
        alert_behavior: typing.Optional[str] = OMIT,
        alert_type: typing.Optional[str] = OMIT,
        user_notes: typing.Optional[str] = OMIT,
        publishers: typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]] = OMIT,
        schedules: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alert:
        """
        Creates a new alert.

        Parameters
        ----------
        user_id : str

        alert_system : str

        conditions : typing.Sequence[PostAlertsRequestConditionsItem]

        name : typing.Optional[str]

        alert_behavior : typing.Optional[str]

        alert_type : typing.Optional[str]

        user_notes : typing.Optional[str]

        publishers : typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]]

        schedules : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing the newly created alert.

        Examples
        --------
        from fern.alerts import PostAlertsRequestConditionsItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.create_alert(
            user_id="me",
            alert_system="barchart.com",
            conditions=[PostAlertsRequestConditionsItem()],
        )
        """
        _response = self._raw_client.create_alert(
            user_id=user_id,
            alert_system=alert_system,
            conditions=conditions,
            name=name,
            alert_behavior=alert_behavior,
            alert_type=alert_type,
            user_notes=user_notes,
            publishers=publishers,
            schedules=schedules,
            request_options=request_options,
        )
        return _response.data

    def retrieve_alert(self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Alert:
        """
        Retrieves an existing alert.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing requested alert.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.retrieve_alert(
            alert_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
        )
        """
        _response = self._raw_client.retrieve_alert(alert_id, request_options=request_options)
        return _response.data

    def start_stop_alert(
        self,
        alert_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alert:
        """
        Starts or stops an alert.

        Parameters
        ----------
        alert_id_path_param : str
            The UUID for the alert

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema. The response will not be returned until the alert has started (or stopped).

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.start_stop_alert(
            alert_id_path_param="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
        )
        """
        _response = self._raw_client.start_stop_alert(
            alert_id_path_param, alert_id=alert_id, alert_state=alert_state, request_options=request_options
        )
        return _response.data

    def delete_alert(self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Alert:
        """
        Deletes an existing alert, stopping it, if necessary.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing the deleted alert.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.delete_alert(
            alert_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
        )
        """
        _response = self._raw_client.delete_alert(alert_id, request_options=request_options)
        return _response.data

    def retrieve_alerts_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Alert]:
        """
        Retrieves all alerts for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            A JSON document, containing an array of alert objects.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.retrieve_alerts_for_user(
            alert_system="alert_system",
            user_id="user_id",
        )
        """
        _response = self._raw_client.retrieve_alerts_for_user(alert_system, user_id, request_options=request_options)
        return _response.data

    def start_stop_multiple_alerts_for_user(
        self,
        alert_system: str,
        user_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Alert]:
        """
        Starts or stops an zero to many alerts for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id_path_param : str
            The unique identifier of the user (in the :alert_system)

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            A JSON document, containing an array of alert objects.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.start_stop_multiple_alerts_for_user(
            alert_system="alert_system",
            user_id_path_param="user_id",
        )
        """
        _response = self._raw_client.start_stop_multiple_alerts_for_user(
            alert_system,
            user_id_path_param,
            alert_id=alert_id,
            alert_state=alert_state,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    def retrieve_alerts_by_remote_system_key(
        self,
        alert_system: str,
        user_id: str,
        alert_system_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Alert]:
        """
        Retrieves all alerts, for a single user, which have a specific "alert_system_key" property value.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        alert_system_key : str
            The key (specified by the remote system at creation) to match

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            A JSON document, containing an array of alert objects.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.alerts.retrieve_alerts_by_remote_system_key(
            alert_system="alert_system",
            user_id="user_id",
            alert_system_key="alert_system_key",
        )
        """
        _response = self._raw_client.retrieve_alerts_by_remote_system_key(
            alert_system, user_id, alert_system_key, request_options=request_options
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

    async def create_alert(
        self,
        *,
        user_id: str,
        alert_system: str,
        conditions: typing.Sequence[PostAlertsRequestConditionsItem],
        name: typing.Optional[str] = OMIT,
        alert_behavior: typing.Optional[str] = OMIT,
        alert_type: typing.Optional[str] = OMIT,
        user_notes: typing.Optional[str] = OMIT,
        publishers: typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]] = OMIT,
        schedules: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alert:
        """
        Creates a new alert.

        Parameters
        ----------
        user_id : str

        alert_system : str

        conditions : typing.Sequence[PostAlertsRequestConditionsItem]

        name : typing.Optional[str]

        alert_behavior : typing.Optional[str]

        alert_type : typing.Optional[str]

        user_notes : typing.Optional[str]

        publishers : typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]]

        schedules : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing the newly created alert.

        Examples
        --------
        import asyncio

        from fern.alerts import PostAlertsRequestConditionsItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.create_alert(
                user_id="me",
                alert_system="barchart.com",
                conditions=[PostAlertsRequestConditionsItem()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_alert(
            user_id=user_id,
            alert_system=alert_system,
            conditions=conditions,
            name=name,
            alert_behavior=alert_behavior,
            alert_type=alert_type,
            user_notes=user_notes,
            publishers=publishers,
            schedules=schedules,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_alert(self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Alert:
        """
        Retrieves an existing alert.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing requested alert.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.retrieve_alert(
                alert_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_alert(alert_id, request_options=request_options)
        return _response.data

    async def start_stop_alert(
        self,
        alert_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Alert:
        """
        Starts or stops an alert.

        Parameters
        ----------
        alert_id_path_param : str
            The UUID for the alert

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema. The response will not be returned until the alert has started (or stopped).

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.start_stop_alert(
                alert_id_path_param="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_stop_alert(
            alert_id_path_param, alert_id=alert_id, alert_state=alert_state, request_options=request_options
        )
        return _response.data

    async def delete_alert(self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Alert:
        """
        Deletes an existing alert, stopping it, if necessary.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            A JSON document, conforming to the alert schema, representing the deleted alert.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.delete_alert(
                alert_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_alert(alert_id, request_options=request_options)
        return _response.data

    async def retrieve_alerts_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Alert]:
        """
        Retrieves all alerts for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            A JSON document, containing an array of alert objects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.retrieve_alerts_for_user(
                alert_system="alert_system",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_alerts_for_user(
            alert_system, user_id, request_options=request_options
        )
        return _response.data

    async def start_stop_multiple_alerts_for_user(
        self,
        alert_system: str,
        user_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Alert]:
        """
        Starts or stops an zero to many alerts for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id_path_param : str
            The unique identifier of the user (in the :alert_system)

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            A JSON document, containing an array of alert objects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.start_stop_multiple_alerts_for_user(
                alert_system="alert_system",
                user_id_path_param="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_stop_multiple_alerts_for_user(
            alert_system,
            user_id_path_param,
            alert_id=alert_id,
            alert_state=alert_state,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_alerts_by_remote_system_key(
        self,
        alert_system: str,
        user_id: str,
        alert_system_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Alert]:
        """
        Retrieves all alerts, for a single user, which have a specific "alert_system_key" property value.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        alert_system_key : str
            The key (specified by the remote system at creation) to match

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            A JSON document, containing an array of alert objects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.alerts.retrieve_alerts_by_remote_system_key(
                alert_system="alert_system",
                user_id="user_id",
                alert_system_key="alert_system_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_alerts_by_remote_system_key(
            alert_system, user_id, alert_system_key, request_options=request_options
        )
        return _response.data
