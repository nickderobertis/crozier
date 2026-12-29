

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.metric_profile import MetricProfile
from .raw_client import AsyncRawMetricsClient, RawMetricsClient


class MetricsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetricsClient
        """
        return self._raw_client

    def metric_profiles(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[MetricProfile]:
        """
        Every registered metric profile: the definition behind each score.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MetricProfile]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.metric_profiles()
        """
        _response = self._raw_client.metric_profiles(request_options=request_options)
        return _response.data

    def metric_profile(
        self, profile_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MetricProfile:
        """
        Parameters
        ----------
        profile_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricProfile
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.metric_profile(
            profile_id="profile_id",
        )
        """
        _response = self._raw_client.metric_profile(profile_id, request_options=request_options)
        return _response.data


class AsyncMetricsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetricsClient
        """
        return self._raw_client

    async def metric_profiles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MetricProfile]:
        """
        Every registered metric profile: the definition behind each score.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MetricProfile]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.metric_profiles()


        asyncio.run(main())
        """
        _response = await self._raw_client.metric_profiles(request_options=request_options)
        return _response.data

    async def metric_profile(
        self, profile_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MetricProfile:
        """
        Parameters
        ----------
        profile_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricProfile
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.metric_profile(
                profile_id="profile_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.metric_profile(profile_id, request_options=request_options)
        return _response.data
