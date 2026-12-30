

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application import Application
from ..types.application_summary import ApplicationSummary
from ..types.ok_response import OkResponse
from .raw_client import AsyncRawApplicationsClient, RawApplicationsClient


OMIT = typing.cast(typing.Any, ...)


class ApplicationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationsClient
        """
        return self._raw_client

    def list_applications(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ApplicationSummary]:
        """
        Every tracked application in the workspace, newest first (owner-only; invariant 8).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApplicationSummary]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.applications.list_applications(
            workspace_id="workspace_id",
        )
        """
        _response = self._raw_client.list_applications(workspace_id, request_options=request_options)
        return _response.data

    def apply(
        self,
        workspace_id: str,
        *,
        base_version: int,
        cv_id: str,
        company: typing.Optional[str] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        Lock a finished CV against a job and move it to the tracker (owner-only). Enforces the export
        gate (invariant 2): 409 `ExportBlocked` while any net-new bullet is unsigned. 409 `stale` if the
        CV moved since the client read it; 409 `alreadyApplied` if it's already tracked; 422 if no job
        title can be resolved; 404 if the CV doesn't exist in this workspace.

        Parameters
        ----------
        workspace_id : str

        base_version : int

        cv_id : str

        company : typing.Optional[str]

        job_title : typing.Optional[str]

        job_url : typing.Optional[str]

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.applications.apply(
            workspace_id="workspace_id",
            base_version=1,
            cv_id="cvId",
        )
        """
        _response = self._raw_client.apply(
            workspace_id,
            base_version=base_version,
            cv_id=cv_id,
            company=company,
            job_title=job_title,
            job_url=job_url,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def get_by_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[ApplicationSummary]:
        """
        The application tracking this CV as `ApplicationSummary`, or JSON `null` when the CV isn't
        applied (owner-gated) — the workspace calls this on every load/refocus to redirect a locked
        deep-link to the tracker. Returns 200 `null` (not 404) so the probe never logs a red console
        error; a non-member still 403s (invariant 8), and a cross-tenant miss is the same
        information-free `null`.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[ApplicationSummary]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.applications.get_by_cv(
            workspace_id="workspace_id",
            cv_id="cv_id",
        )
        """
        _response = self._raw_client.get_by_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    def get_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Application:
        """
        The full application (job metadata + status timeline) for the owner. 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.applications.get_application(
            workspace_id="workspace_id",
            application_id="application_id",
        )
        """
        _response = self._raw_client.get_application(workspace_id, application_id, request_options=request_options)
        return _response.data

    def delete_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OkResponse:
        """
        Remove a tracked application AND the locked CV it froze (owner-only). Unknown/cross-tenant id
        → 404. Returns `200 {ok}` (not 204) so the shared `api()` client, which parses every body,
        doesn't throw.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OkResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.applications.delete_application(
            workspace_id="workspace_id",
            application_id="application_id",
        )
        """
        _response = self._raw_client.delete_application(workspace_id, application_id, request_options=request_options)
        return _response.data

    def update_recruiter(
        self,
        workspace_id: str,
        application_id: str,
        *,
        recruiter_email: typing.Optional[str] = OMIT,
        recruiter_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        Set the whole recruiter contact (name + email) on an application (owner-only). Both keys are
        required (an omitted key → 422); a non-empty invalid email → 422 (request validation). 404 if
        unknown. Full-replace, last-write-wins (invariant 7).

        Parameters
        ----------
        workspace_id : str

        application_id : str

        recruiter_email : typing.Optional[str]

        recruiter_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.applications.update_recruiter(
            workspace_id="workspace_id",
            application_id="application_id",
        )
        """
        _response = self._raw_client.update_recruiter(
            workspace_id,
            application_id,
            recruiter_email=recruiter_email,
            recruiter_name=recruiter_name,
            request_options=request_options,
        )
        return _response.data

    def update_stage(
        self,
        workspace_id: str,
        application_id: str,
        *,
        stage: str,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        Advance the status pipeline + append a timeline note (owner-only). 422 for a stage not in the
        application's `stages`; 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        stage : str

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.applications.update_stage(
            workspace_id="workspace_id",
            application_id="application_id",
            stage="stage",
        )
        """
        _response = self._raw_client.update_stage(
            workspace_id, application_id, stage=stage, note=note, request_options=request_options
        )
        return _response.data


class AsyncApplicationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationsClient
        """
        return self._raw_client

    async def list_applications(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ApplicationSummary]:
        """
        Every tracked application in the workspace, newest first (owner-only; invariant 8).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApplicationSummary]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.applications.list_applications(
                workspace_id="workspace_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_applications(workspace_id, request_options=request_options)
        return _response.data

    async def apply(
        self,
        workspace_id: str,
        *,
        base_version: int,
        cv_id: str,
        company: typing.Optional[str] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        Lock a finished CV against a job and move it to the tracker (owner-only). Enforces the export
        gate (invariant 2): 409 `ExportBlocked` while any net-new bullet is unsigned. 409 `stale` if the
        CV moved since the client read it; 409 `alreadyApplied` if it's already tracked; 422 if no job
        title can be resolved; 404 if the CV doesn't exist in this workspace.

        Parameters
        ----------
        workspace_id : str

        base_version : int

        cv_id : str

        company : typing.Optional[str]

        job_title : typing.Optional[str]

        job_url : typing.Optional[str]

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.applications.apply(
                workspace_id="workspace_id",
                base_version=1,
                cv_id="cvId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply(
            workspace_id,
            base_version=base_version,
            cv_id=cv_id,
            company=company,
            job_title=job_title,
            job_url=job_url,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def get_by_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[ApplicationSummary]:
        """
        The application tracking this CV as `ApplicationSummary`, or JSON `null` when the CV isn't
        applied (owner-gated) — the workspace calls this on every load/refocus to redirect a locked
        deep-link to the tracker. Returns 200 `null` (not 404) so the probe never logs a red console
        error; a non-member still 403s (invariant 8), and a cross-tenant miss is the same
        information-free `null`.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[ApplicationSummary]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.applications.get_by_cv(
                workspace_id="workspace_id",
                cv_id="cv_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_by_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    async def get_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Application:
        """
        The full application (job metadata + status timeline) for the owner. 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.applications.get_application(
                workspace_id="workspace_id",
                application_id="application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_application(
            workspace_id, application_id, request_options=request_options
        )
        return _response.data

    async def delete_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OkResponse:
        """
        Remove a tracked application AND the locked CV it froze (owner-only). Unknown/cross-tenant id
        → 404. Returns `200 {ok}` (not 204) so the shared `api()` client, which parses every body,
        doesn't throw.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OkResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.applications.delete_application(
                workspace_id="workspace_id",
                application_id="application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_application(
            workspace_id, application_id, request_options=request_options
        )
        return _response.data

    async def update_recruiter(
        self,
        workspace_id: str,
        application_id: str,
        *,
        recruiter_email: typing.Optional[str] = OMIT,
        recruiter_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        Set the whole recruiter contact (name + email) on an application (owner-only). Both keys are
        required (an omitted key → 422); a non-empty invalid email → 422 (request validation). 404 if
        unknown. Full-replace, last-write-wins (invariant 7).

        Parameters
        ----------
        workspace_id : str

        application_id : str

        recruiter_email : typing.Optional[str]

        recruiter_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.applications.update_recruiter(
                workspace_id="workspace_id",
                application_id="application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_recruiter(
            workspace_id,
            application_id,
            recruiter_email=recruiter_email,
            recruiter_name=recruiter_name,
            request_options=request_options,
        )
        return _response.data

    async def update_stage(
        self,
        workspace_id: str,
        application_id: str,
        *,
        stage: str,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Application:
        """
        Advance the status pipeline + append a timeline note (owner-only). 422 for a stage not in the
        application's `stages`; 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        stage : str

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Application
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.applications.update_stage(
                workspace_id="workspace_id",
                application_id="application_id",
                stage="stage",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_stage(
            workspace_id, application_id, stage=stage, note=note, request_options=request_options
        )
        return _response.data
