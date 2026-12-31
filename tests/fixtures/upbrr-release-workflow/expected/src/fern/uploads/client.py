

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.client_injection_retry_ref import ClientInjectionRetryRef
from ..types.release_workflow_current import ReleaseWorkflowCurrent
from ..types.release_workflow_upload_action_identity import ReleaseWorkflowUploadActionIdentity
from ..types.release_workflow_upload_client import ReleaseWorkflowUploadClient
from ..types.release_workflow_upload_descriptions import ReleaseWorkflowUploadDescriptions
from ..types.release_workflow_upload_duplicates import ReleaseWorkflowUploadDuplicates
from ..types.release_workflow_upload_execution import ReleaseWorkflowUploadExecution
from ..types.release_workflow_upload_feedback_response import ReleaseWorkflowUploadFeedbackResponse
from ..types.release_workflow_upload_image_hosting import ReleaseWorkflowUploadImageHosting
from ..types.release_workflow_upload_media import ReleaseWorkflowUploadMedia
from ..types.release_workflow_upload_preparation import ReleaseWorkflowUploadPreparation
from ..types.release_workflow_upload_source import ReleaseWorkflowUploadSource
from ..types.release_workflow_upload_torrent import ReleaseWorkflowUploadTorrent
from ..types.release_workflow_upload_trackers import ReleaseWorkflowUploadTrackers
from ..types.release_workflow_upload_unattended import ReleaseWorkflowUploadUnattended
from ..types.workflow_authority import WorkflowAuthority
from .raw_client import AsyncRawUploadsClient, RawUploadsClient
from .types.retry_workflow_uploads_request_retry import RetryWorkflowUploadsRequestRetry


OMIT = typing.cast(typing.Any, ...)


class UploadsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUploadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUploadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUploadsClient
        """
        return self._raw_client

    def create_workflow_upload(
        self,
        *,
        idempotency_key: str,
        source: ReleaseWorkflowUploadSource,
        authority: typing.Optional[WorkflowAuthority] = OMIT,
        client: typing.Optional[ReleaseWorkflowUploadClient] = OMIT,
        descriptions: typing.Optional[ReleaseWorkflowUploadDescriptions] = OMIT,
        duplicates: typing.Optional[ReleaseWorkflowUploadDuplicates] = OMIT,
        execution: typing.Optional[ReleaseWorkflowUploadExecution] = OMIT,
        image_hosting: typing.Optional[ReleaseWorkflowUploadImageHosting] = OMIT,
        media: typing.Optional[ReleaseWorkflowUploadMedia] = OMIT,
        preparation: typing.Optional[ReleaseWorkflowUploadPreparation] = OMIT,
        torrent: typing.Optional[ReleaseWorkflowUploadTorrent] = OMIT,
        trackers: typing.Optional[ReleaseWorkflowUploadTrackers] = OMIT,
        unattended: typing.Optional[ReleaseWorkflowUploadUnattended] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Creates one owner-scoped workflow and drives it toward an upload or debug dry-run behind one durable operation.

        Parameters
        ----------
        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        source : ReleaseWorkflowUploadSource

        authority : typing.Optional[WorkflowAuthority]

        client : typing.Optional[ReleaseWorkflowUploadClient]

        descriptions : typing.Optional[ReleaseWorkflowUploadDescriptions]

        duplicates : typing.Optional[ReleaseWorkflowUploadDuplicates]

        execution : typing.Optional[ReleaseWorkflowUploadExecution]

        image_hosting : typing.Optional[ReleaseWorkflowUploadImageHosting]

        media : typing.Optional[ReleaseWorkflowUploadMedia]

        preparation : typing.Optional[ReleaseWorkflowUploadPreparation]

        torrent : typing.Optional[ReleaseWorkflowUploadTorrent]

        trackers : typing.Optional[ReleaseWorkflowUploadTrackers]

        unattended : typing.Optional[ReleaseWorkflowUploadUnattended]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            An idempotent replay returned an already terminal composite upload.

        Examples
        --------
        from fern import (
            FernApi,
            ReleaseWorkflowUploadClient,
            ReleaseWorkflowUploadExecution,
            ReleaseWorkflowUploadMode,
            ReleaseWorkflowUploadSource,
            ReleaseWorkflowUploadTrackers,
            ReleaseWorkflowUploadUnattended,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.create_workflow_upload(
            idempotency_key="example-command-001",
            client=ReleaseWorkflowUploadClient(
                no_seed=True,
            ),
            execution=ReleaseWorkflowUploadExecution(
                mode=ReleaseWorkflowUploadMode.DEBUG,
            ),
            source=ReleaseWorkflowUploadSource(
                path="D:\\Example Release 2026",
            ),
            trackers=ReleaseWorkflowUploadTrackers(
                include=["EXAMPLE"],
            ),
            unattended=ReleaseWorkflowUploadUnattended(
                confirm=False,
            ),
        )
        """
        _response = self._raw_client.create_workflow_upload(
            idempotency_key=idempotency_key,
            source=source,
            authority=authority,
            client=client,
            descriptions=descriptions,
            duplicates=duplicates,
            execution=execution,
            image_hosting=image_hosting,
            media=media,
            preparation=preparation,
            torrent=torrent,
            trackers=trackers,
            unattended=unattended,
            request_options=request_options,
        )
        return _response.data

    def submit_workflow_upload_feedback(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        action: ReleaseWorkflowUploadActionIdentity,
        response: ReleaseWorkflowUploadFeedbackResponse,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Resolves one exact pending action and starts one new composite operation when more work can proceed.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        action : ReleaseWorkflowUploadActionIdentity

        response : ReleaseWorkflowUploadFeedbackResponse

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Feedback replay returned an already terminal composite upload.

        Examples
        --------
        from fern import (
            FernApi,
            ReleaseWorkflowUploadActionIdentity,
            ReleaseWorkflowUploadDuplicateReview,
            ReleaseWorkflowUploadFeedbackKind,
            ReleaseWorkflowUploadFeedbackResponse,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.submit_workflow_upload_feedback(
            workflow_id="workflow-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            action=ReleaseWorkflowUploadActionIdentity(
                id="action-example",
                workflow_revision=14,
            ),
            response=ReleaseWorkflowUploadFeedbackResponse(
                duplicate_review=ReleaseWorkflowUploadDuplicateReview(
                    decision="ignored",
                    tracker_id="EXAMPLE",
                ),
                kind=ReleaseWorkflowUploadFeedbackKind.DUPLICATE_REVIEW,
            ),
        )
        """
        _response = self._raw_client.submit_workflow_upload_feedback(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            action=action,
            response=response,
            request_options=request_options,
        )
        return _response.data

    def retry_workflow_client_injections(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        retry: ClientInjectionRetryRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Retries selected client injections from retained registered tracker artifacts without resubmitting tracker uploads.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        retry : ClientInjectionRetryRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal client-injection retry attached.

        Examples
        --------
        from fern import ClientInjectionRetryRef, FernApi, UploadResultRef

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.retry_workflow_client_injections(
            workflow_id="workflow-example",
            result_id="result-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            retry=ClientInjectionRetryRef(
                result=UploadResultRef(
                    id="id",
                    revision=1,
                ),
                tracker_ids=["trackerIds"],
            ),
        )
        """
        _response = self._raw_client.retry_workflow_client_injections(
            workflow_id,
            result_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            retry=retry,
            request_options=request_options,
        )
        return _response.data

    def retry_workflow_uploads(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        no_seed: bool,
        retry: RetryWorkflowUploadsRequestRetry,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts durable upload retries for selected failed trackers from the route-bound prior result.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        no_seed : bool

        retry : RetryWorkflowUploadsRequestRetry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal upload retry attached.

        Examples
        --------
        from fern.uploads import (
            RetryWorkflowUploadsRequestRetry,
            RetryWorkflowUploadsRequestRetryResult,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.retry_workflow_uploads(
            workflow_id="workflow-example",
            result_id="result-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            no_seed=True,
            retry=RetryWorkflowUploadsRequestRetry(
                result=RetryWorkflowUploadsRequestRetryResult(
                    revision=1,
                ),
                tracker_ids=["trackerIds"],
            ),
        )
        """
        _response = self._raw_client.retry_workflow_uploads(
            workflow_id,
            result_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            no_seed=no_seed,
            retry=retry,
            request_options=request_options,
        )
        return _response.data


class AsyncUploadsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUploadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUploadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUploadsClient
        """
        return self._raw_client

    async def create_workflow_upload(
        self,
        *,
        idempotency_key: str,
        source: ReleaseWorkflowUploadSource,
        authority: typing.Optional[WorkflowAuthority] = OMIT,
        client: typing.Optional[ReleaseWorkflowUploadClient] = OMIT,
        descriptions: typing.Optional[ReleaseWorkflowUploadDescriptions] = OMIT,
        duplicates: typing.Optional[ReleaseWorkflowUploadDuplicates] = OMIT,
        execution: typing.Optional[ReleaseWorkflowUploadExecution] = OMIT,
        image_hosting: typing.Optional[ReleaseWorkflowUploadImageHosting] = OMIT,
        media: typing.Optional[ReleaseWorkflowUploadMedia] = OMIT,
        preparation: typing.Optional[ReleaseWorkflowUploadPreparation] = OMIT,
        torrent: typing.Optional[ReleaseWorkflowUploadTorrent] = OMIT,
        trackers: typing.Optional[ReleaseWorkflowUploadTrackers] = OMIT,
        unattended: typing.Optional[ReleaseWorkflowUploadUnattended] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Creates one owner-scoped workflow and drives it toward an upload or debug dry-run behind one durable operation.

        Parameters
        ----------
        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        source : ReleaseWorkflowUploadSource

        authority : typing.Optional[WorkflowAuthority]

        client : typing.Optional[ReleaseWorkflowUploadClient]

        descriptions : typing.Optional[ReleaseWorkflowUploadDescriptions]

        duplicates : typing.Optional[ReleaseWorkflowUploadDuplicates]

        execution : typing.Optional[ReleaseWorkflowUploadExecution]

        image_hosting : typing.Optional[ReleaseWorkflowUploadImageHosting]

        media : typing.Optional[ReleaseWorkflowUploadMedia]

        preparation : typing.Optional[ReleaseWorkflowUploadPreparation]

        torrent : typing.Optional[ReleaseWorkflowUploadTorrent]

        trackers : typing.Optional[ReleaseWorkflowUploadTrackers]

        unattended : typing.Optional[ReleaseWorkflowUploadUnattended]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            An idempotent replay returned an already terminal composite upload.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ReleaseWorkflowUploadClient,
            ReleaseWorkflowUploadExecution,
            ReleaseWorkflowUploadMode,
            ReleaseWorkflowUploadSource,
            ReleaseWorkflowUploadTrackers,
            ReleaseWorkflowUploadUnattended,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.create_workflow_upload(
                idempotency_key="example-command-001",
                client=ReleaseWorkflowUploadClient(
                    no_seed=True,
                ),
                execution=ReleaseWorkflowUploadExecution(
                    mode=ReleaseWorkflowUploadMode.DEBUG,
                ),
                source=ReleaseWorkflowUploadSource(
                    path="D:\\Example Release 2026",
                ),
                trackers=ReleaseWorkflowUploadTrackers(
                    include=["EXAMPLE"],
                ),
                unattended=ReleaseWorkflowUploadUnattended(
                    confirm=False,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_workflow_upload(
            idempotency_key=idempotency_key,
            source=source,
            authority=authority,
            client=client,
            descriptions=descriptions,
            duplicates=duplicates,
            execution=execution,
            image_hosting=image_hosting,
            media=media,
            preparation=preparation,
            torrent=torrent,
            trackers=trackers,
            unattended=unattended,
            request_options=request_options,
        )
        return _response.data

    async def submit_workflow_upload_feedback(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        action: ReleaseWorkflowUploadActionIdentity,
        response: ReleaseWorkflowUploadFeedbackResponse,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Resolves one exact pending action and starts one new composite operation when more work can proceed.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        action : ReleaseWorkflowUploadActionIdentity

        response : ReleaseWorkflowUploadFeedbackResponse

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Feedback replay returned an already terminal composite upload.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ReleaseWorkflowUploadActionIdentity,
            ReleaseWorkflowUploadDuplicateReview,
            ReleaseWorkflowUploadFeedbackKind,
            ReleaseWorkflowUploadFeedbackResponse,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.submit_workflow_upload_feedback(
                workflow_id="workflow-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                action=ReleaseWorkflowUploadActionIdentity(
                    id="action-example",
                    workflow_revision=14,
                ),
                response=ReleaseWorkflowUploadFeedbackResponse(
                    duplicate_review=ReleaseWorkflowUploadDuplicateReview(
                        decision="ignored",
                        tracker_id="EXAMPLE",
                    ),
                    kind=ReleaseWorkflowUploadFeedbackKind.DUPLICATE_REVIEW,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_workflow_upload_feedback(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            action=action,
            response=response,
            request_options=request_options,
        )
        return _response.data

    async def retry_workflow_client_injections(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        retry: ClientInjectionRetryRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Retries selected client injections from retained registered tracker artifacts without resubmitting tracker uploads.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        retry : ClientInjectionRetryRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal client-injection retry attached.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ClientInjectionRetryRef, UploadResultRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.retry_workflow_client_injections(
                workflow_id="workflow-example",
                result_id="result-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                retry=ClientInjectionRetryRef(
                    result=UploadResultRef(
                        id="id",
                        revision=1,
                    ),
                    tracker_ids=["trackerIds"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_workflow_client_injections(
            workflow_id,
            result_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            retry=retry,
            request_options=request_options,
        )
        return _response.data

    async def retry_workflow_uploads(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        no_seed: bool,
        retry: RetryWorkflowUploadsRequestRetry,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts durable upload retries for selected failed trackers from the route-bound prior result.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        no_seed : bool

        retry : RetryWorkflowUploadsRequestRetry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal upload retry attached.

        Examples
        --------
        import asyncio

        from fern.uploads import (
            RetryWorkflowUploadsRequestRetry,
            RetryWorkflowUploadsRequestRetryResult,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.retry_workflow_uploads(
                workflow_id="workflow-example",
                result_id="result-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                no_seed=True,
                retry=RetryWorkflowUploadsRequestRetry(
                    result=RetryWorkflowUploadsRequestRetryResult(
                        revision=1,
                    ),
                    tracker_ids=["trackerIds"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_workflow_uploads(
            workflow_id,
            result_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            no_seed=no_seed,
            retry=retry,
            request_options=request_options,
        )
        return _response.data
