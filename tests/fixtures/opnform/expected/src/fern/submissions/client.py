

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.export_job_status import ExportJobStatus
from ..types.submission import Submission
from ..types.submission_attribution import SubmissionAttribution
from ..types.submission_meta import SubmissionMeta
from .raw_client import AsyncRawSubmissionsClient, RawSubmissionsClient
from .types.delete_open_forms_id_submissions_submission_id_response import (
    DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
)
from .types.get_open_forms_id_submissions_request_status import GetOpenFormsIdSubmissionsRequestStatus
from .types.get_open_forms_id_submissions_response import GetOpenFormsIdSubmissionsResponse
from .types.post_forms_slug_answer_response import PostFormsSlugAnswerResponse
from .types.post_open_forms_id_submissions_export_response import PostOpenFormsIdSubmissionsExportResponse


OMIT = typing.cast(typing.Any, ...)


class SubmissionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubmissionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubmissionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubmissionsClient
        """
        return self._raw_client

    def create_submission(
        self,
        slug: str,
        *,
        completion_time: typing.Optional[float] = OMIT,
        is_partial: typing.Optional[bool] = OMIT,
        tracking_parameters: typing.Optional[SubmissionAttribution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostFormsSlugAnswerResponse:
        """
        Create a new submission for a form. Public endpoint - no authentication required.

        Parameters
        ----------
        slug : str

        completion_time : typing.Optional[float]
            Time in seconds it took to complete the form

        is_partial : typing.Optional[bool]
            If you want to submit your form as partial

        tracking_parameters : typing.Optional[SubmissionAttribution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostFormsSlugAnswerResponse
            Form submission saved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.submissions.create_submission(
            slug="slug",
        )
        """
        _response = self._raw_client.create_submission(
            slug,
            completion_time=completion_time,
            is_partial=is_partial,
            tracking_parameters=tracking_parameters,
            request_options=request_options,
        )
        return _response.data

    def list_submissions(
        self,
        id: float,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        search: typing.Optional[str] = None,
        status: typing.Optional[GetOpenFormsIdSubmissionsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOpenFormsIdSubmissionsResponse:
        """
        Requires `forms-read`. Supports pagination, search, and status filtering.

        Parameters
        ----------
        id : float

        page : typing.Optional[float]
            Pagination page number

        per_page : typing.Optional[float]
            Number of results per page

        search : typing.Optional[str]
            Search term to filter submissions by field values

        status : typing.Optional[GetOpenFormsIdSubmissionsRequestStatus]
            Filter by submission status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOpenFormsIdSubmissionsResponse
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.submissions.list_submissions(
            id=1.1,
        )
        """
        _response = self._raw_client.list_submissions(
            id, page=page, per_page=per_page, search=search, status=status, request_options=request_options
        )
        return _response.data

    def export_submissions_csv(
        self, id: float, *, columns: typing.Dict[str, bool], request_options: typing.Optional[RequestOptions] = None
    ) -> PostOpenFormsIdSubmissionsExportResponse:
        """
        Export submissions as CSV. Large exports are processed asynchronously. Requires `forms-read`.

        Parameters
        ----------
        id : float

        columns : typing.Dict[str, bool]
            Object mapping field IDs, system columns, or namespaced attribution columns (for example meta.attribution.utm_source) to booleans.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenFormsIdSubmissionsExportResponse
            Synchronous export (CSV file) or asynchronous export (job status)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.submissions.export_submissions_csv(
            id=1.1,
            columns={"key": True},
        )
        """
        _response = self._raw_client.export_submissions_csv(id, columns=columns, request_options=request_options)
        return _response.data

    def check_export_status(
        self, id: float, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExportJobStatus:
        """
        Check the status of an asynchronous export job. Requires `forms-read`.

        Parameters
        ----------
        id : float

        job_id : str
            Export job identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportJobStatus
            Export job status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.submissions.check_export_status(
            id=1.1,
            job_id="job_id",
        )
        """
        _response = self._raw_client.check_export_status(id, job_id, request_options=request_options)
        return _response.data

    def update_submission(
        self,
        id_: float,
        submission_id: float,
        *,
        id: typing.Optional[float] = OMIT,
        form_id: typing.Optional[float] = OMIT,
        completion_time: typing.Optional[float] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        meta: typing.Optional[SubmissionMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Submission:
        """
        Update a submission. Requires `forms-write` ability.

        Parameters
        ----------
        id_ : float

        submission_id : float

        id : typing.Optional[float]
            Unique submission ID

        form_id : typing.Optional[float]
            ID of the parent form

        completion_time : typing.Optional[float]
            Time taken to complete the form in seconds

        data : typing.Optional[typing.Dict[str, typing.Any]]
            Contains form field responses plus metadata (status, created_at, id)

        meta : typing.Optional[SubmissionMeta]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Submission
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.submissions.update_submission(
            id_=1.1,
            submission_id=1.1,
        )
        """
        _response = self._raw_client.update_submission(
            id_,
            submission_id,
            id=id,
            form_id=form_id,
            completion_time=completion_time,
            data=data,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    def delete_submission(
        self, id: float, submission_id: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenFormsIdSubmissionsSubmissionIdResponse:
        """
        Requires `forms-write`.

        Parameters
        ----------
        id : float
            The ID of the form.

        submission_id : float
            The ID of the submission to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenFormsIdSubmissionsSubmissionIdResponse
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.submissions.delete_submission(
            id=1.1,
            submission_id=1.1,
        )
        """
        _response = self._raw_client.delete_submission(id, submission_id, request_options=request_options)
        return _response.data


class AsyncSubmissionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubmissionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubmissionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubmissionsClient
        """
        return self._raw_client

    async def create_submission(
        self,
        slug: str,
        *,
        completion_time: typing.Optional[float] = OMIT,
        is_partial: typing.Optional[bool] = OMIT,
        tracking_parameters: typing.Optional[SubmissionAttribution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostFormsSlugAnswerResponse:
        """
        Create a new submission for a form. Public endpoint - no authentication required.

        Parameters
        ----------
        slug : str

        completion_time : typing.Optional[float]
            Time in seconds it took to complete the form

        is_partial : typing.Optional[bool]
            If you want to submit your form as partial

        tracking_parameters : typing.Optional[SubmissionAttribution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostFormsSlugAnswerResponse
            Form submission saved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.submissions.create_submission(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_submission(
            slug,
            completion_time=completion_time,
            is_partial=is_partial,
            tracking_parameters=tracking_parameters,
            request_options=request_options,
        )
        return _response.data

    async def list_submissions(
        self,
        id: float,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        search: typing.Optional[str] = None,
        status: typing.Optional[GetOpenFormsIdSubmissionsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOpenFormsIdSubmissionsResponse:
        """
        Requires `forms-read`. Supports pagination, search, and status filtering.

        Parameters
        ----------
        id : float

        page : typing.Optional[float]
            Pagination page number

        per_page : typing.Optional[float]
            Number of results per page

        search : typing.Optional[str]
            Search term to filter submissions by field values

        status : typing.Optional[GetOpenFormsIdSubmissionsRequestStatus]
            Filter by submission status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOpenFormsIdSubmissionsResponse
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.submissions.list_submissions(
                id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_submissions(
            id, page=page, per_page=per_page, search=search, status=status, request_options=request_options
        )
        return _response.data

    async def export_submissions_csv(
        self, id: float, *, columns: typing.Dict[str, bool], request_options: typing.Optional[RequestOptions] = None
    ) -> PostOpenFormsIdSubmissionsExportResponse:
        """
        Export submissions as CSV. Large exports are processed asynchronously. Requires `forms-read`.

        Parameters
        ----------
        id : float

        columns : typing.Dict[str, bool]
            Object mapping field IDs, system columns, or namespaced attribution columns (for example meta.attribution.utm_source) to booleans.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenFormsIdSubmissionsExportResponse
            Synchronous export (CSV file) or asynchronous export (job status)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.submissions.export_submissions_csv(
                id=1.1,
                columns={"key": True},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_submissions_csv(id, columns=columns, request_options=request_options)
        return _response.data

    async def check_export_status(
        self, id: float, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExportJobStatus:
        """
        Check the status of an asynchronous export job. Requires `forms-read`.

        Parameters
        ----------
        id : float

        job_id : str
            Export job identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportJobStatus
            Export job status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.submissions.check_export_status(
                id=1.1,
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_export_status(id, job_id, request_options=request_options)
        return _response.data

    async def update_submission(
        self,
        id_: float,
        submission_id: float,
        *,
        id: typing.Optional[float] = OMIT,
        form_id: typing.Optional[float] = OMIT,
        completion_time: typing.Optional[float] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        meta: typing.Optional[SubmissionMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Submission:
        """
        Update a submission. Requires `forms-write` ability.

        Parameters
        ----------
        id_ : float

        submission_id : float

        id : typing.Optional[float]
            Unique submission ID

        form_id : typing.Optional[float]
            ID of the parent form

        completion_time : typing.Optional[float]
            Time taken to complete the form in seconds

        data : typing.Optional[typing.Dict[str, typing.Any]]
            Contains form field responses plus metadata (status, created_at, id)

        meta : typing.Optional[SubmissionMeta]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Submission
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.submissions.update_submission(
                id_=1.1,
                submission_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_submission(
            id_,
            submission_id,
            id=id,
            form_id=form_id,
            completion_time=completion_time,
            data=data,
            meta=meta,
            request_options=request_options,
        )
        return _response.data

    async def delete_submission(
        self, id: float, submission_id: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenFormsIdSubmissionsSubmissionIdResponse:
        """
        Requires `forms-write`.

        Parameters
        ----------
        id : float
            The ID of the form.

        submission_id : float
            The ID of the submission to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenFormsIdSubmissionsSubmissionIdResponse
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.submissions.delete_submission(
                id=1.1,
                submission_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_submission(id, submission_id, request_options=request_options)
        return _response.data
