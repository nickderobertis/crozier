

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.integrity_report import IntegrityReport
from ..types.integrity_report_response_dto import IntegrityReportResponseDto
from ..types.integrity_report_summary_response_dto import IntegrityReportSummaryResponseDto
from ..types.maintenance_action import MaintenanceAction
from ..types.maintenance_auth_dto import MaintenanceAuthDto
from ..types.maintenance_detect_install_response_dto import MaintenanceDetectInstallResponseDto
from ..types.maintenance_status_response_dto import MaintenanceStatusResponseDto
from .raw_client import AsyncRawMaintenanceAdminClient, RawMaintenanceAdminClient


OMIT = typing.cast(typing.Any, ...)


class MaintenanceAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMaintenanceAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMaintenanceAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMaintenanceAdminClient
        """
        return self._raw_client

    def get_integrity_report(
        self,
        *,
        type: IntegrityReport,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IntegrityReportResponseDto:
        """
        Get all flagged items by integrity report type

        Parameters
        ----------
        type : IntegrityReport

        cursor : typing.Optional[str]
            Cursor for pagination

        limit : typing.Optional[int]
            Number of items per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IntegrityReportResponseDto


        Examples
        --------
        from fern import FernApi, IntegrityReport

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.maintenance_admin.get_integrity_report(
            type=IntegrityReport.UNTRACKED_FILE,
        )
        """
        _response = self._raw_client.get_integrity_report(
            type=type, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    def delete_integrity_report(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a given report item and perform corresponding deletion (e.g. trash asset, delete file)

        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )
        client.maintenance_admin.delete_integrity_report(
            id="id",
        )
        """
        _response = self._raw_client.delete_integrity_report(id, request_options=request_options)
        return _response.data

    def get_integrity_report_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Download the untracked/broken file if one exists

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.get_integrity_report_file(id, request_options=request_options) as r:
            yield from r.data

    def get_integrity_report_csv(
        self, type: IntegrityReport, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Get all integrity report entries for a given type as a CSV

        Parameters
        ----------
        type : IntegrityReport

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.get_integrity_report_csv(type, request_options=request_options) as r:
            yield from r.data

    def get_integrity_report_summary(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IntegrityReportSummaryResponseDto:
        """
        Get a count of the items flagged in each integrity report

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IntegrityReportSummaryResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.maintenance_admin.get_integrity_report_summary()
        """
        _response = self._raw_client.get_integrity_report_summary(request_options=request_options)
        return _response.data

    def set_maintenance_mode(
        self,
        *,
        action: MaintenanceAction,
        restore_backup_filename: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Put Immich into or take it out of maintenance mode

        Parameters
        ----------
        action : MaintenanceAction

        restore_backup_filename : typing.Optional[str]
            Restore backup filename

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, MaintenanceAction

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.maintenance_admin.set_maintenance_mode(
            action=MaintenanceAction.START,
        )
        """
        _response = self._raw_client.set_maintenance_mode(
            action=action, restore_backup_filename=restore_backup_filename, request_options=request_options
        )
        return _response.data

    def detect_prior_install(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MaintenanceDetectInstallResponseDto:
        """
        Collect integrity checks and other heuristics about local data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaintenanceDetectInstallResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.maintenance_admin.detect_prior_install()
        """
        _response = self._raw_client.detect_prior_install(request_options=request_options)
        return _response.data

    def maintenance_login(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> MaintenanceAuthDto:
        """
        Login with maintenance token or cookie to receive current information and perform further actions.

        Parameters
        ----------
        token : typing.Optional[str]
            Maintenance token

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaintenanceAuthDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.maintenance_admin.maintenance_login()
        """
        _response = self._raw_client.maintenance_login(token=token, request_options=request_options)
        return _response.data

    def get_maintenance_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MaintenanceStatusResponseDto:
        """
        Fetch information about the currently running maintenance action.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaintenanceStatusResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.maintenance_admin.get_maintenance_status()
        """
        _response = self._raw_client.get_maintenance_status(request_options=request_options)
        return _response.data


class AsyncMaintenanceAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMaintenanceAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMaintenanceAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMaintenanceAdminClient
        """
        return self._raw_client

    async def get_integrity_report(
        self,
        *,
        type: IntegrityReport,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IntegrityReportResponseDto:
        """
        Get all flagged items by integrity report type

        Parameters
        ----------
        type : IntegrityReport

        cursor : typing.Optional[str]
            Cursor for pagination

        limit : typing.Optional[int]
            Number of items per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IntegrityReportResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IntegrityReport

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.maintenance_admin.get_integrity_report(
                type=IntegrityReport.UNTRACKED_FILE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_integrity_report(
            type=type, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def delete_integrity_report(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a given report item and perform corresponding deletion (e.g. trash asset, delete file)

        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.maintenance_admin.delete_integrity_report(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_integrity_report(id, request_options=request_options)
        return _response.data

    async def get_integrity_report_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Download the untracked/broken file if one exists

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.get_integrity_report_file(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_integrity_report_csv(
        self, type: IntegrityReport, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Get all integrity report entries for a given type as a CSV

        Parameters
        ----------
        type : IntegrityReport

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.get_integrity_report_csv(type, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_integrity_report_summary(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IntegrityReportSummaryResponseDto:
        """
        Get a count of the items flagged in each integrity report

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IntegrityReportSummaryResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.maintenance_admin.get_integrity_report_summary()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_integrity_report_summary(request_options=request_options)
        return _response.data

    async def set_maintenance_mode(
        self,
        *,
        action: MaintenanceAction,
        restore_backup_filename: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Put Immich into or take it out of maintenance mode

        Parameters
        ----------
        action : MaintenanceAction

        restore_backup_filename : typing.Optional[str]
            Restore backup filename

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MaintenanceAction

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.maintenance_admin.set_maintenance_mode(
                action=MaintenanceAction.START,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_maintenance_mode(
            action=action, restore_backup_filename=restore_backup_filename, request_options=request_options
        )
        return _response.data

    async def detect_prior_install(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MaintenanceDetectInstallResponseDto:
        """
        Collect integrity checks and other heuristics about local data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaintenanceDetectInstallResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.maintenance_admin.detect_prior_install()


        asyncio.run(main())
        """
        _response = await self._raw_client.detect_prior_install(request_options=request_options)
        return _response.data

    async def maintenance_login(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> MaintenanceAuthDto:
        """
        Login with maintenance token or cookie to receive current information and perform further actions.

        Parameters
        ----------
        token : typing.Optional[str]
            Maintenance token

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaintenanceAuthDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.maintenance_admin.maintenance_login()


        asyncio.run(main())
        """
        _response = await self._raw_client.maintenance_login(token=token, request_options=request_options)
        return _response.data

    async def get_maintenance_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MaintenanceStatusResponseDto:
        """
        Fetch information about the currently running maintenance action.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaintenanceStatusResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.maintenance_admin.get_maintenance_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_maintenance_status(request_options=request_options)
        return _response.data
