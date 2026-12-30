

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_map_string_integer import ApiResponseMapStringInteger
from ..types.api_response_mission_archive_config import ApiResponseMissionArchiveConfig
from ..types.api_response_string import ApiResponseString
from .raw_client import AsyncRawRetentionApiClient, RawRetentionApiClient


OMIT = typing.cast(typing.Any, ...)


class RetentionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRetentionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRetentionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRetentionApiClient
        """
        return self._raw_client

    def get_retention_service_schedule(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.get_retention_service_schedule()
        """
        _response = self._raw_client.get_retention_service_schedule(request_options=request_options)
        return _response.data

    def set_retention_service_schedule(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.set_retention_service_schedule(
            request="string",
        )
        """
        _response = self._raw_client.set_retention_service_schedule(request=request, request_options=request_options)
        return _response.data

    def schedule_resource_expiration(
        self, name: str, time: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str

        time : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.schedule_resource_expiration(
            name="name",
            time=1000000,
        )
        """
        _response = self._raw_client.schedule_resource_expiration(name, time, request_options=request_options)
        return _response.data

    def get_retention_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.get_retention_policy()
        """
        _response = self._raw_client.get_retention_policy(request_options=request_options)
        return _response.data

    def update_retention_policy(
        self, *, request: typing.Dict[str, int], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringInteger:
        """
        Parameters
        ----------
        request : typing.Dict[str, int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.update_retention_policy(
            request={"key": 1},
        )
        """
        _response = self._raw_client.update_retention_policy(request=request, request_options=request_options)
        return _response.data

    def get_mission_archive_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionArchiveConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionArchiveConfig
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.get_mission_archive_config()
        """
        _response = self._raw_client.get_mission_archive_config(request_options=request_options)
        return _response.data

    def update_mission_archive_config(
        self,
        *,
        cron_expression: typing.Optional[str] = OMIT,
        archive_mission_by_no_content_activity: typing.Optional[bool] = OMIT,
        archive_mission_by_no_subscription_activity: typing.Optional[bool] = OMIT,
        time_to_archive_after_no_activity_days: typing.Optional[float] = OMIT,
        remove_from_archive_after_days: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMissionArchiveConfig:
        """
        Parameters
        ----------
        cron_expression : typing.Optional[str]

        archive_mission_by_no_content_activity : typing.Optional[bool]

        archive_mission_by_no_subscription_activity : typing.Optional[bool]

        time_to_archive_after_no_activity_days : typing.Optional[float]

        remove_from_archive_after_days : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionArchiveConfig
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.update_mission_archive_config()
        """
        _response = self._raw_client.update_mission_archive_config(
            cron_expression=cron_expression,
            archive_mission_by_no_content_activity=archive_mission_by_no_content_activity,
            archive_mission_by_no_subscription_activity=archive_mission_by_no_subscription_activity,
            time_to_archive_after_no_activity_days=time_to_archive_after_no_activity_days,
            remove_from_archive_after_days=remove_from_archive_after_days,
            request_options=request_options,
        )
        return _response.data

    def schedule_mission_expiration(
        self, name: str, time: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str

        time : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.schedule_mission_expiration(
            name="name",
            time=1000000,
        )
        """
        _response = self._raw_client.schedule_mission_expiration(name, time, request_options=request_options)
        return _response.data

    def restore_mission_from_archive(
        self, *, request: int, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.restore_mission_from_archive(
            request=1,
        )
        """
        _response = self._raw_client.restore_mission_from_archive(request=request, request_options=request_options)
        return _response.data

    def get_mission_archive(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.retention_api.get_mission_archive()
        """
        _response = self._raw_client.get_mission_archive(request_options=request_options)
        return _response.data


class AsyncRetentionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRetentionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRetentionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRetentionApiClient
        """
        return self._raw_client

    async def get_retention_service_schedule(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.get_retention_service_schedule()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_retention_service_schedule(request_options=request_options)
        return _response.data

    async def set_retention_service_schedule(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.set_retention_service_schedule(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_retention_service_schedule(
            request=request, request_options=request_options
        )
        return _response.data

    async def schedule_resource_expiration(
        self, name: str, time: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str

        time : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.schedule_resource_expiration(
                name="name",
                time=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.schedule_resource_expiration(name, time, request_options=request_options)
        return _response.data

    async def get_retention_policy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringInteger:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.get_retention_policy()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_retention_policy(request_options=request_options)
        return _response.data

    async def update_retention_policy(
        self, *, request: typing.Dict[str, int], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringInteger:
        """
        Parameters
        ----------
        request : typing.Dict[str, int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.update_retention_policy(
                request={"key": 1},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_retention_policy(request=request, request_options=request_options)
        return _response.data

    async def get_mission_archive_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionArchiveConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionArchiveConfig
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.get_mission_archive_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_archive_config(request_options=request_options)
        return _response.data

    async def update_mission_archive_config(
        self,
        *,
        cron_expression: typing.Optional[str] = OMIT,
        archive_mission_by_no_content_activity: typing.Optional[bool] = OMIT,
        archive_mission_by_no_subscription_activity: typing.Optional[bool] = OMIT,
        time_to_archive_after_no_activity_days: typing.Optional[float] = OMIT,
        remove_from_archive_after_days: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMissionArchiveConfig:
        """
        Parameters
        ----------
        cron_expression : typing.Optional[str]

        archive_mission_by_no_content_activity : typing.Optional[bool]

        archive_mission_by_no_subscription_activity : typing.Optional[bool]

        time_to_archive_after_no_activity_days : typing.Optional[float]

        remove_from_archive_after_days : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionArchiveConfig
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.update_mission_archive_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_mission_archive_config(
            cron_expression=cron_expression,
            archive_mission_by_no_content_activity=archive_mission_by_no_content_activity,
            archive_mission_by_no_subscription_activity=archive_mission_by_no_subscription_activity,
            time_to_archive_after_no_activity_days=time_to_archive_after_no_activity_days,
            remove_from_archive_after_days=remove_from_archive_after_days,
            request_options=request_options,
        )
        return _response.data

    async def schedule_mission_expiration(
        self, name: str, time: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str

        time : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.schedule_mission_expiration(
                name="name",
                time=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.schedule_mission_expiration(name, time, request_options=request_options)
        return _response.data

    async def restore_mission_from_archive(
        self, *, request: int, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.restore_mission_from_archive(
                request=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_mission_from_archive(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_mission_archive(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.retention_api.get_mission_archive()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_archive(request_options=request_options)
        return _response.data
