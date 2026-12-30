

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.age_grouping_strategy import AgeGroupingStrategy
from ..types.health_check_response import HealthCheckResponse
from ..types.success_response import SuccessResponse
from ..types.system_configuration_response import SystemConfigurationResponse
from .raw_client import AsyncRawConfigurationClient, RawConfigurationClient


OMIT = typing.cast(typing.Any, ...)


class ConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfigurationClient
        """
        return self._raw_client

    def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> SystemConfigurationResponse:
        """
        Get current system configuration.

        This endpoint returns the current system configuration including
        model settings, threshold parameters, and age grouping strategy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemConfigurationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.configuration.get_config()
        """
        _response = self._raw_client.get_config(request_options=request_options)
        return _response.data

    def update_config(
        self,
        *,
        age_grouping_strategy: typing.Optional[AgeGroupingStrategy] = OMIT,
        max_age_group_span: typing.Optional[float] = OMIT,
        min_samples_per_group: typing.Optional[int] = OMIT,
        threshold_percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        Update system configuration.

        This endpoint updates various system configuration settings
        including thresholds and age grouping parameters.

        Parameters
        ----------
        age_grouping_strategy : typing.Optional[AgeGroupingStrategy]

        max_age_group_span : typing.Optional[float]

        min_samples_per_group : typing.Optional[int]

        threshold_percentile : typing.Optional[float]
            Percentile for threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.configuration.update_config()
        """
        _response = self._raw_client.update_config(
            age_grouping_strategy=age_grouping_strategy,
            max_age_group_span=max_age_group_span,
            min_samples_per_group=min_samples_per_group,
            threshold_percentile=threshold_percentile,
            request_options=request_options,
        )
        return _response.data

    def update_age_grouping(
        self,
        *,
        age_grouping_strategy: typing.Optional[AgeGroupingStrategy] = OMIT,
        max_age_group_span: typing.Optional[float] = OMIT,
        min_samples_per_group: typing.Optional[int] = OMIT,
        threshold_percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        Modify age grouping strategy.

        This endpoint updates the age grouping configuration and can
        optionally trigger recreation of age group models.

        Parameters
        ----------
        age_grouping_strategy : typing.Optional[AgeGroupingStrategy]

        max_age_group_span : typing.Optional[float]

        min_samples_per_group : typing.Optional[int]

        threshold_percentile : typing.Optional[float]
            Percentile for threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.configuration.update_age_grouping()
        """
        _response = self._raw_client.update_age_grouping(
            age_grouping_strategy=age_grouping_strategy,
            max_age_group_span=max_age_group_span,
            min_samples_per_group=min_samples_per_group,
            threshold_percentile=threshold_percentile,
            request_options=request_options,
        )
        return _response.data

    def health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthCheckResponse:
        """
        System health check endpoint.

        This endpoint provides information about the health and status
        of various system components.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthCheckResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.configuration.health_check()
        """
        _response = self._raw_client.health_check(request_options=request_options)
        return _response.data

    def reset_system(
        self, *, confirm: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Reset system configuration and models.

        WARNING: This endpoint deactivates all models and clears caches.
        Use with caution in production environments.

        Parameters
        ----------
        confirm : typing.Optional[bool]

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
        client.configuration.reset_system()
        """
        _response = self._raw_client.reset_system(confirm=confirm, request_options=request_options)
        return _response.data

    def get_system_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get comprehensive system statistics.

        This endpoint provides detailed statistics about the system
        including data distribution, model performance, and usage metrics.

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
        client.configuration.get_system_stats()
        """
        _response = self._raw_client.get_system_stats(request_options=request_options)
        return _response.data

    def update_threshold_settings(
        self,
        *,
        threshold: float,
        percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        Update global threshold settings.

        This endpoint recalculates thresholds for all active models
        using the specified percentile value from the request body.

        Parameters
        ----------
        threshold : float
            New threshold value

        percentile : typing.Optional[float]
            Percentile for automatic threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.configuration.update_threshold_settings(
            threshold=1.1,
        )
        """
        _response = self._raw_client.update_threshold_settings(
            threshold=threshold, percentile=percentile, request_options=request_options
        )
        return _response.data


class AsyncConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfigurationClient
        """
        return self._raw_client

    async def get_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SystemConfigurationResponse:
        """
        Get current system configuration.

        This endpoint returns the current system configuration including
        model settings, threshold parameters, and age grouping strategy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemConfigurationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.configuration.get_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config(request_options=request_options)
        return _response.data

    async def update_config(
        self,
        *,
        age_grouping_strategy: typing.Optional[AgeGroupingStrategy] = OMIT,
        max_age_group_span: typing.Optional[float] = OMIT,
        min_samples_per_group: typing.Optional[int] = OMIT,
        threshold_percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        Update system configuration.

        This endpoint updates various system configuration settings
        including thresholds and age grouping parameters.

        Parameters
        ----------
        age_grouping_strategy : typing.Optional[AgeGroupingStrategy]

        max_age_group_span : typing.Optional[float]

        min_samples_per_group : typing.Optional[int]

        threshold_percentile : typing.Optional[float]
            Percentile for threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.configuration.update_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config(
            age_grouping_strategy=age_grouping_strategy,
            max_age_group_span=max_age_group_span,
            min_samples_per_group=min_samples_per_group,
            threshold_percentile=threshold_percentile,
            request_options=request_options,
        )
        return _response.data

    async def update_age_grouping(
        self,
        *,
        age_grouping_strategy: typing.Optional[AgeGroupingStrategy] = OMIT,
        max_age_group_span: typing.Optional[float] = OMIT,
        min_samples_per_group: typing.Optional[int] = OMIT,
        threshold_percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        Modify age grouping strategy.

        This endpoint updates the age grouping configuration and can
        optionally trigger recreation of age group models.

        Parameters
        ----------
        age_grouping_strategy : typing.Optional[AgeGroupingStrategy]

        max_age_group_span : typing.Optional[float]

        min_samples_per_group : typing.Optional[int]

        threshold_percentile : typing.Optional[float]
            Percentile for threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.configuration.update_age_grouping()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_age_grouping(
            age_grouping_strategy=age_grouping_strategy,
            max_age_group_span=max_age_group_span,
            min_samples_per_group=min_samples_per_group,
            threshold_percentile=threshold_percentile,
            request_options=request_options,
        )
        return _response.data

    async def health_check(self, *, request_options: typing.Optional[RequestOptions] = None) -> HealthCheckResponse:
        """
        System health check endpoint.

        This endpoint provides information about the health and status
        of various system components.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HealthCheckResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.configuration.health_check()


        asyncio.run(main())
        """
        _response = await self._raw_client.health_check(request_options=request_options)
        return _response.data

    async def reset_system(
        self, *, confirm: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Reset system configuration and models.

        WARNING: This endpoint deactivates all models and clears caches.
        Use with caution in production environments.

        Parameters
        ----------
        confirm : typing.Optional[bool]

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
            await client.configuration.reset_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_system(confirm=confirm, request_options=request_options)
        return _response.data

    async def get_system_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get comprehensive system statistics.

        This endpoint provides detailed statistics about the system
        including data distribution, model performance, and usage metrics.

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
            await client.configuration.get_system_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system_stats(request_options=request_options)
        return _response.data

    async def update_threshold_settings(
        self,
        *,
        threshold: float,
        percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        Update global threshold settings.

        This endpoint recalculates thresholds for all active models
        using the specified percentile value from the request body.

        Parameters
        ----------
        threshold : float
            New threshold value

        percentile : typing.Optional[float]
            Percentile for automatic threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.configuration.update_threshold_settings(
                threshold=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_threshold_settings(
            threshold=threshold, percentile=percentile, request_options=request_options
        )
        return _response.data
