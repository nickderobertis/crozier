

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.screening_configuration import ScreeningConfiguration
from ..types.screening_configuration_limits import ScreeningConfigurationLimits
from ..types.screening_operator_configuration import ScreeningOperatorConfiguration
from ..types.screening_operator_configuration_actions import ScreeningOperatorConfigurationActions
from ..types.screening_operator_configuration_silhouette import ScreeningOperatorConfigurationSilhouette
from ..types.screening_operator_state import ScreeningOperatorState
from .raw_client import AsyncRawScreeningClient, RawScreeningClient


OMIT = typing.cast(typing.Any, ...)


class ScreeningClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawScreeningClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawScreeningClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawScreeningClient
        """
        return self._raw_client

    def get_screening_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningConfiguration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningConfiguration
            Screening general configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.get_screening_configuration()
        """
        _response = self._raw_client.get_screening_configuration(request_options=request_options)
        return _response.data

    def post_screening_configuration(
        self,
        *,
        screening_mode: typing.Optional[str] = OMIT,
        palette: typing.Optional[str] = OMIT,
        image_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        screening_mode : typing.Optional[str]

        palette : typing.Optional[str]

        image_mode : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.post_screening_configuration()
        """
        _response = self._raw_client.post_screening_configuration(
            screening_mode=screening_mode, palette=palette, image_mode=image_mode, request_options=request_options
        )
        return _response.data

    def get_screening_limits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningConfigurationLimits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningConfigurationLimits
            Available options for screening general configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.get_screening_limits()
        """
        _response = self._raw_client.get_screening_limits(request_options=request_options)
        return _response.data

    def get_screening_operator_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningOperatorConfiguration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningOperatorConfiguration
            Screening operator mode configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.get_screening_operator_configuration()
        """
        _response = self._raw_client.get_screening_operator_configuration(request_options=request_options)
        return _response.data

    def post_screening_operator_configuration(
        self,
        *,
        sample_interval: typing.Optional[float] = OMIT,
        offset: typing.Optional[float] = OMIT,
        silhouette: typing.Optional[ScreeningOperatorConfigurationSilhouette] = OMIT,
        actions: typing.Optional[ScreeningOperatorConfigurationActions] = OMIT,
        samples_limit: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        sample_interval : typing.Optional[float]
            Interval between sample capturing

        offset : typing.Optional[float]
            Alarm threshold margin

        silhouette : typing.Optional[ScreeningOperatorConfigurationSilhouette]
            Silhouette presented on stream

        actions : typing.Optional[ScreeningOperatorConfigurationActions]

        samples_limit : typing.Optional[float]
            Number of required captured samples

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.post_screening_operator_configuration()
        """
        _response = self._raw_client.post_screening_operator_configuration(
            sample_interval=sample_interval,
            offset=offset,
            silhouette=silhouette,
            actions=actions,
            samples_limit=samples_limit,
            request_options=request_options,
        )
        return _response.data

    def post_screening_operator_capture_sample(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Capture new sample

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.post_screening_operator_capture_sample()
        """
        _response = self._raw_client.post_screening_operator_capture_sample(request_options=request_options)
        return _response.data

    def post_screening_operator_reset_samples(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Clear all samples

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.post_screening_operator_reset_samples()
        """
        _response = self._raw_client.post_screening_operator_reset_samples(request_options=request_options)
        return _response.data

    def get_screening_operator_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningOperatorState:
        """
        Read current screening state

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningOperatorState
            Screening operator mode current state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.screening.get_screening_operator_state()
        """
        _response = self._raw_client.get_screening_operator_state(request_options=request_options)
        return _response.data


class AsyncScreeningClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawScreeningClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawScreeningClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawScreeningClient
        """
        return self._raw_client

    async def get_screening_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningConfiguration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningConfiguration
            Screening general configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.get_screening_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_screening_configuration(request_options=request_options)
        return _response.data

    async def post_screening_configuration(
        self,
        *,
        screening_mode: typing.Optional[str] = OMIT,
        palette: typing.Optional[str] = OMIT,
        image_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        screening_mode : typing.Optional[str]

        palette : typing.Optional[str]

        image_mode : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.post_screening_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_screening_configuration(
            screening_mode=screening_mode, palette=palette, image_mode=image_mode, request_options=request_options
        )
        return _response.data

    async def get_screening_limits(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningConfigurationLimits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningConfigurationLimits
            Available options for screening general configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.get_screening_limits()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_screening_limits(request_options=request_options)
        return _response.data

    async def get_screening_operator_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningOperatorConfiguration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningOperatorConfiguration
            Screening operator mode configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.get_screening_operator_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_screening_operator_configuration(request_options=request_options)
        return _response.data

    async def post_screening_operator_configuration(
        self,
        *,
        sample_interval: typing.Optional[float] = OMIT,
        offset: typing.Optional[float] = OMIT,
        silhouette: typing.Optional[ScreeningOperatorConfigurationSilhouette] = OMIT,
        actions: typing.Optional[ScreeningOperatorConfigurationActions] = OMIT,
        samples_limit: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        sample_interval : typing.Optional[float]
            Interval between sample capturing

        offset : typing.Optional[float]
            Alarm threshold margin

        silhouette : typing.Optional[ScreeningOperatorConfigurationSilhouette]
            Silhouette presented on stream

        actions : typing.Optional[ScreeningOperatorConfigurationActions]

        samples_limit : typing.Optional[float]
            Number of required captured samples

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.post_screening_operator_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_screening_operator_configuration(
            sample_interval=sample_interval,
            offset=offset,
            silhouette=silhouette,
            actions=actions,
            samples_limit=samples_limit,
            request_options=request_options,
        )
        return _response.data

    async def post_screening_operator_capture_sample(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Capture new sample

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.post_screening_operator_capture_sample()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_screening_operator_capture_sample(request_options=request_options)
        return _response.data

    async def post_screening_operator_reset_samples(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Clear all samples

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.post_screening_operator_reset_samples()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_screening_operator_reset_samples(request_options=request_options)
        return _response.data

    async def get_screening_operator_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScreeningOperatorState:
        """
        Read current screening state

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScreeningOperatorState
            Screening operator mode current state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.screening.get_screening_operator_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_screening_operator_state(request_options=request_options)
        return _response.data
