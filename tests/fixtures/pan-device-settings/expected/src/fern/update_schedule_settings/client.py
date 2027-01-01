

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.update_schedule import UpdateSchedule
from .raw_client import AsyncRawUpdateScheduleSettingsClient, RawUpdateScheduleSettingsClient


OMIT = typing.cast(typing.Any, ...)


class UpdateScheduleSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUpdateScheduleSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUpdateScheduleSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUpdateScheduleSettingsClient
        """
        return self._raw_client

    def list_update_schedule_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UpdateSchedule]:
        """
        Retrieve a list of update schedule settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UpdateSchedule]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_schedule_settings.list_update_schedule_settings()
        """
        _response = self._raw_client.list_update_schedule_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_update_schedule_settings(
        self, *, request: UpdateSchedule, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateSchedule:
        """
        Create new update schedule settings.

        Parameters
        ----------
        request : UpdateSchedule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSchedule
            Created

        Examples
        --------
        from fern import FernApi, UpdateScheduleFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_schedule_settings.create_update_schedule_settings(
            request=UpdateScheduleFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_update_schedule_settings(request=request, request_options=request_options)
        return _response.data

    def get_update_schedule_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateSchedule:
        """
        Retrieve existing update schedule settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSchedule
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_schedule_settings.get_update_schedule_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_update_schedule_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_update_schedule_settings_by_id(
        self, id: str, *, request: UpdateSchedule, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateSchedule:
        """
        Update the update schedule settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : UpdateSchedule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSchedule
            OK

        Examples
        --------
        from fern import FernApi, UpdateScheduleFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_schedule_settings.update_update_schedule_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=UpdateScheduleFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_update_schedule_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_update_schedule_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the update schedule settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_schedule_settings.delete_update_schedule_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_update_schedule_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncUpdateScheduleSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUpdateScheduleSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUpdateScheduleSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUpdateScheduleSettingsClient
        """
        return self._raw_client

    async def list_update_schedule_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UpdateSchedule]:
        """
        Retrieve a list of update schedule settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UpdateSchedule]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_schedule_settings.list_update_schedule_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_update_schedule_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_update_schedule_settings(
        self, *, request: UpdateSchedule, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateSchedule:
        """
        Create new update schedule settings.

        Parameters
        ----------
        request : UpdateSchedule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSchedule
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UpdateScheduleFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_schedule_settings.create_update_schedule_settings(
                request=UpdateScheduleFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_schedule_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_update_schedule_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateSchedule:
        """
        Retrieve existing update schedule settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSchedule
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_schedule_settings.get_update_schedule_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_update_schedule_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_update_schedule_settings_by_id(
        self, id: str, *, request: UpdateSchedule, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateSchedule:
        """
        Update the update schedule settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : UpdateSchedule

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSchedule
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UpdateScheduleFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_schedule_settings.update_update_schedule_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=UpdateScheduleFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_update_schedule_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_update_schedule_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the update schedule settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_schedule_settings.delete_update_schedule_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_update_schedule_settings_by_id(id, request_options=request_options)
        return _response.data
