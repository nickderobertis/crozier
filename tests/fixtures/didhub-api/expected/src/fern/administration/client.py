

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.admin_overview_response import AdminOverviewResponse
from ..types.database_query_response import DatabaseQueryResponse
from ..types.paginated_audit_log_response import PaginatedAuditLogResponse
from ..types.paginated_job_run_response import PaginatedJobRunResponse
from ..types.update_check_response import UpdateCheckResponse
from ..types.update_run_response import UpdateRunResponse
from ..types.upload_directory_reload_response import UploadDirectoryReloadResponse
from .raw_client import AsyncRawAdministrationClient, RawAdministrationClient


OMIT = typing.cast(typing.Any, ...)


class AdministrationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdministrationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdministrationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdministrationClient
        """
        return self._raw_client

    def reload_upload_directory(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadDirectoryReloadResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadDirectoryReloadResponse
            Reload status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.administration.reload_upload_directory()
        """
        _response = self._raw_client.reload_upload_directory(request_options=request_options)
        return _response.data

    def check_for_updates(self, *, request_options: typing.Optional[RequestOptions] = None) -> UpdateCheckResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateCheckResponse
            Update check result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.administration.check_for_updates()
        """
        _response = self._raw_client.check_for_updates(request_options=request_options)
        return _response.data

    def run_updater(self, *, request_options: typing.Optional[RequestOptions] = None) -> UpdateRunResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRunResponse
            Update triggered

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.administration.run_updater()
        """
        _response = self._raw_client.run_updater(request_options=request_options)
        return _response.data

    def get_admin_overview(self, *, request_options: typing.Optional[RequestOptions] = None) -> AdminOverviewResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminOverviewResponse
            Admin overview statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.administration.get_admin_overview()
        """
        _response = self._raw_client.get_admin_overview(request_options=request_options)
        return _response.data

    def run_database_query(
        self,
        *,
        table: str,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatabaseQueryResponse:
        """
        Parameters
        ----------
        table : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatabaseQueryResponse
            Query result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.administration.run_database_query(
            table="table",
        )
        """
        _response = self._raw_client.run_database_query(
            table=table, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def list_audit_logs(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAuditLogResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAuditLogResponse
            Paginated audit logs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.administration.list_audit_logs()
        """
        _response = self._raw_client.list_audit_logs(page=page, per_page=per_page, request_options=request_options)
        return _response.data

    def clear_audit_logs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            token="YOUR_TOKEN",
        )
        client.administration.clear_audit_logs()
        """
        _response = self._raw_client.clear_audit_logs(request_options=request_options)
        return _response.data

    def list_job_runs(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedJobRunResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedJobRunResponse
            Paginated job runs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.administration.list_job_runs()
        """
        _response = self._raw_client.list_job_runs(page=page, per_page=per_page, request_options=request_options)
        return _response.data

    def clear_job_runs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            token="YOUR_TOKEN",
        )
        client.administration.clear_job_runs()
        """
        _response = self._raw_client.clear_job_runs(request_options=request_options)
        return _response.data

    def run_job(self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        job_name : str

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
        client.administration.run_job(
            job_name="jobName",
        )
        """
        _response = self._raw_client.run_job(job_name, request_options=request_options)
        return _response.data

    def trigger_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            token="YOUR_TOKEN",
        )
        client.administration.trigger_backup()
        """
        _response = self._raw_client.trigger_backup(request_options=request_options)
        return _response.data

    def restore_backup(self, *, upload_id: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        upload_id : str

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
        client.administration.restore_backup(
            upload_id="uploadId",
        )
        """
        _response = self._raw_client.restore_backup(upload_id=upload_id, request_options=request_options)
        return _response.data


class AsyncAdministrationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdministrationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdministrationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdministrationClient
        """
        return self._raw_client

    async def reload_upload_directory(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadDirectoryReloadResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadDirectoryReloadResponse
            Reload status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.reload_upload_directory()


        asyncio.run(main())
        """
        _response = await self._raw_client.reload_upload_directory(request_options=request_options)
        return _response.data

    async def check_for_updates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateCheckResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateCheckResponse
            Update check result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.check_for_updates()


        asyncio.run(main())
        """
        _response = await self._raw_client.check_for_updates(request_options=request_options)
        return _response.data

    async def run_updater(self, *, request_options: typing.Optional[RequestOptions] = None) -> UpdateRunResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRunResponse
            Update triggered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.run_updater()


        asyncio.run(main())
        """
        _response = await self._raw_client.run_updater(request_options=request_options)
        return _response.data

    async def get_admin_overview(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminOverviewResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminOverviewResponse
            Admin overview statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.get_admin_overview()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_admin_overview(request_options=request_options)
        return _response.data

    async def run_database_query(
        self,
        *,
        table: str,
        limit: typing.Optional[int] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatabaseQueryResponse:
        """
        Parameters
        ----------
        table : str

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatabaseQueryResponse
            Query result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.run_database_query(
                table="table",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_database_query(
            table=table, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def list_audit_logs(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedAuditLogResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedAuditLogResponse
            Paginated audit logs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.list_audit_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_audit_logs(
            page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def clear_audit_logs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.clear_audit_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_audit_logs(request_options=request_options)
        return _response.data

    async def list_job_runs(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedJobRunResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedJobRunResponse
            Paginated job runs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.list_job_runs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_job_runs(page=page, per_page=per_page, request_options=request_options)
        return _response.data

    async def clear_job_runs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.clear_job_runs()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_job_runs(request_options=request_options)
        return _response.data

    async def run_job(self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        job_name : str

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
            await client.administration.run_job(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_job(job_name, request_options=request_options)
        return _response.data

    async def trigger_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.administration.trigger_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_backup(request_options=request_options)
        return _response.data

    async def restore_backup(self, *, upload_id: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        upload_id : str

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
            await client.administration.restore_backup(
                upload_id="uploadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_backup(upload_id=upload_id, request_options=request_options)
        return _response.data
