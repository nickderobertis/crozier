

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawHealthClient, RawHealthClient


OMIT = typing.cast(typing.Any, ...)


class HealthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHealthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHealthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHealthClient
        """
        return self._raw_client

    def get_current_alerts(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get current system alerts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.get_current_alerts()
        """
        _response = self._raw_client.get_current_alerts(request_options=request_options)
        return _response.data

    def update_alert_thresholds(
        self, *, request: typing.Dict[str, float], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Update system alert thresholds.

        Parameters
        ----------
        request : typing.Dict[str, float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.update_alert_thresholds(
            request={"key": 1.1},
        )
        """
        _response = self._raw_client.update_alert_thresholds(request=request, request_options=request_options)
        return _response.data

    def basic_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Basic health check endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.basic_health_check()
        """
        _response = self._raw_client.basic_health_check(request_options=request_options)
        return _response.data

    def component_health_check(
        self, component_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get health status for a specific component.

        Parameters
        ----------
        component_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.component_health_check(
            component_name="component_name",
        )
        """
        _response = self._raw_client.component_health_check(component_name, request_options=request_options)
        return _response.data

    def detailed_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Detailed health check with system information.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.detailed_health_check()
        """
        _response = self._raw_client.detailed_health_check(request_options=request_options)
        return _response.data

    def get_system_metrics(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get current system metrics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.get_system_metrics()
        """
        _response = self._raw_client.get_system_metrics(request_options=request_options)
        return _response.data

    def get_metrics_history(
        self, *, hours: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get historical system metrics.

        Parameters
        ----------
        hours : typing.Optional[int]
            Hours of history to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.get_metrics_history()
        """
        _response = self._raw_client.get_metrics_history(hours=hours, request_options=request_options)
        return _response.data

    def get_system_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get overall system status summary.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.get_system_status()
        """
        _response = self._raw_client.get_system_status(request_options=request_options)
        return _response.data

    def health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Health check endpoint for monitoring.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.health.health_check()
        """
        _response = self._raw_client.health_check(request_options=request_options)
        return _response.data


class AsyncHealthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHealthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHealthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHealthClient
        """
        return self._raw_client

    async def get_current_alerts(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get current system alerts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.get_current_alerts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_alerts(request_options=request_options)
        return _response.data

    async def update_alert_thresholds(
        self, *, request: typing.Dict[str, float], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Update system alert thresholds.

        Parameters
        ----------
        request : typing.Dict[str, float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.update_alert_thresholds(
                request={"key": 1.1},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_alert_thresholds(request=request, request_options=request_options)
        return _response.data

    async def basic_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Basic health check endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.basic_health_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.basic_health_check(request_options=request_options)
        return _response.data

    async def component_health_check(
        self, component_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get health status for a specific component.

        Parameters
        ----------
        component_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.component_health_check(
                component_name="component_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.component_health_check(component_name, request_options=request_options)
        return _response.data

    async def detailed_health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Detailed health check with system information.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.detailed_health_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.detailed_health_check(request_options=request_options)
        return _response.data

    async def get_system_metrics(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get current system metrics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.get_system_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system_metrics(request_options=request_options)
        return _response.data

    async def get_metrics_history(
        self, *, hours: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get historical system metrics.

        Parameters
        ----------
        hours : typing.Optional[int]
            Hours of history to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.get_metrics_history()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_metrics_history(hours=hours, request_options=request_options)
        return _response.data

    async def get_system_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get overall system status summary.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.get_system_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system_status(request_options=request_options)
        return _response.data

    async def health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Health check endpoint for monitoring.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.health.health_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.health_check(request_options=request_options)
        return _response.data
