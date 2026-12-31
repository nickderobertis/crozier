

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.frame_preview import FramePreview
from ..types.media_artifact_set_ref import MediaArtifactSetRef
from ..types.media_attachment import MediaAttachment
from ..types.media_plan import MediaPlan
from ..types.public_resource_id import PublicResourceId
from ..types.release_workflow_current import ReleaseWorkflowCurrent
from ..types.workflow_resource_ref import WorkflowResourceRef
from .raw_client import AsyncRawMediaClient, RawMediaClient
from .types.delete_workflow_media_request_media import DeleteWorkflowMediaRequestMedia
from .types.remove_workflow_hosted_images_request_media import RemoveWorkflowHostedImagesRequestMedia
from .types.reorder_workflow_media_request_media import ReorderWorkflowMediaRequestMedia
from .types.retry_workflow_image_host_request_media import RetryWorkflowImageHostRequestMedia
from .types.select_workflow_media_request_media import SelectWorkflowMediaRequestMedia
from .types.upload_workflow_images_request_media import UploadWorkflowImagesRequestMedia


OMIT = typing.cast(typing.Any, ...)


class MediaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMediaClient
        """
        return self._raw_client

    def attach_workflow_media(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        attachments: typing.Sequence[MediaAttachment],
        media: typing.Optional[MediaArtifactSetRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Attaches staged resources to the workflow's current media lineage.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        attachments : typing.Sequence[MediaAttachment]

        media : typing.Optional[MediaArtifactSetRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after attaching media.

        Examples
        --------
        from fern import FernApi, MediaAttachment, WorkflowResourceRef

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.attach_workflow_media(
            workflow_id="workflow-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            attachments=[
                MediaAttachment(
                    kind="kind",
                    purpose="purpose",
                    resource=WorkflowResourceRef(
                        id="id",
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.attach_workflow_media(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            attachments=attachments,
            media=media,
            request_options=request_options,
        )
        return _response.data

    def get_workflow_media_plan(
        self, workflow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MediaPlan:
        """
        Returns the safe media capture and artifact plan for the workflow.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaPlan
            Current media plan.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.get_workflow_media_plan(
            workflow_id="workflow-example",
        )
        """
        _response = self._raw_client.get_workflow_media_plan(workflow_id, request_options=request_options)
        return _response.data

    def preview_workflow_media_frame(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        timestamp_seconds: float,
        disc_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FramePreview:
        """
        Creates a non-authoritative frame preview at the requested timestamp.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        timestamp_seconds : float

        disc_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FramePreview
            Created frame preview metadata.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.preview_workflow_media_frame(
            workflow_id="workflow-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            timestamp_seconds=1.1,
        )
        """
        _response = self._raw_client.preview_workflow_media_frame(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            timestamp_seconds=timestamp_seconds,
            disc_id=disc_id,
            request_options=request_options,
        )
        return _response.data

    def open_workflow_media_preview(
        self, workflow_id: str, preview_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Streams a retained preview with its runtime image content type.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        preview_id : str
            Retained frame-preview identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Preview image bytes. Runtime content types include PNG, JPEG, and WebP.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.open_workflow_media_preview(
            workflow_id="workflowId",
            preview_id="previewId",
        )
        """
        with self._raw_client.open_workflow_media_preview(
            workflow_id, preview_id, request_options=request_options
        ) as r:
            yield from r.data

    def stage_workflow_media_resource(
        self,
        workflow_id: str,
        *,
        if_match: str,
        file: core.File,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResourceRef:
        """
        Stages one PNG, JPEG, or WebP resource of at most 20 MiB.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResourceRef
            Staged workflow resource reference.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.stage_workflow_media_resource(
            workflow_id="workflow-example",
            if_match='"1"',
        )
        """
        _response = self._raw_client.stage_workflow_media_resource(
            workflow_id, if_match=if_match, file=file, request_options=request_options
        )
        return _response.data

    def open_workflow_media_artifact(
        self,
        workflow_id: str,
        media_id: str,
        artifact_id: str,
        *,
        revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Streams an artifact from the exact requested media revision with its runtime image content type.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        artifact_id : str
            Opaque public artifact identifier.

        revision : int
            Exact positive revision of the route-bound media artifact set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Media artifact bytes. Runtime content types include PNG, JPEG, and WebP.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.open_workflow_media_artifact(
            workflow_id="workflowId",
            media_id="mediaId",
            artifact_id="artifactId",
            revision=1,
        )
        """
        with self._raw_client.open_workflow_media_artifact(
            workflow_id, media_id, artifact_id, revision=revision, request_options=request_options
        ) as r:
            yield from r.data

    def delete_workflow_media(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: DeleteWorkflowMediaRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Deletes retained artifacts from the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : DeleteWorkflowMediaRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after deleting media.

        Examples
        --------
        from fern.media import DeleteWorkflowMediaRequestMedia

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.delete_workflow_media(
            workflow_id="workflow-example",
            media_id="media-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            artifact_ids=["artifactIds"],
            media=DeleteWorkflowMediaRequestMedia(
                revision=1,
            ),
        )
        """
        _response = self._raw_client.delete_workflow_media(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            request_options=request_options,
        )
        return _response.data

    def remove_workflow_hosted_images(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: RemoveWorkflowHostedImagesRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Removes hosted outcomes for selected route-bound media artifacts.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : RemoveWorkflowHostedImagesRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after removing hosted images.

        Examples
        --------
        from fern.media import RemoveWorkflowHostedImagesRequestMedia

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.remove_workflow_hosted_images(
            workflow_id="workflow-example",
            media_id="media-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            artifact_ids=["artifactIds"],
            media=RemoveWorkflowHostedImagesRequestMedia(
                revision=1,
            ),
        )
        """
        _response = self._raw_client.remove_workflow_hosted_images(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            request_options=request_options,
        )
        return _response.data

    def retry_workflow_image_host(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        host: str,
        media: RetryWorkflowImageHostRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts a durable retry for a prior image-hosting failure.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        host : str

        media : RetryWorkflowImageHostRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal image-hosting retry attached.

        Examples
        --------
        from fern.media import RetryWorkflowImageHostRequestMedia

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.retry_workflow_image_host(
            workflow_id="workflow-example",
            media_id="media-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            artifact_ids=["artifactIds"],
            host="host",
            media=RetryWorkflowImageHostRequestMedia(
                revision=1,
            ),
        )
        """
        _response = self._raw_client.retry_workflow_image_host(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            host=host,
            media=media,
            request_options=request_options,
        )
        return _response.data

    def upload_workflow_images(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        media: UploadWorkflowImagesRequestMedia,
        artifact_ids: typing.Optional[typing.Sequence[PublicResourceId]] = OMIT,
        host: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts durable image-hosting work for selected artifacts in the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        media : UploadWorkflowImagesRequestMedia

        artifact_ids : typing.Optional[typing.Sequence[PublicResourceId]]

        host : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal image-hosting operation attached.

        Examples
        --------
        from fern.media import UploadWorkflowImagesRequestMedia

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.upload_workflow_images(
            workflow_id="workflow-example",
            media_id="media-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            media=UploadWorkflowImagesRequestMedia(
                revision=1,
            ),
        )
        """
        _response = self._raw_client.upload_workflow_images(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            media=media,
            artifact_ids=artifact_ids,
            host=host,
            request_options=request_options,
        )
        return _response.data

    def reorder_workflow_media(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: ReorderWorkflowMediaRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Establishes the exact artifact order for the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : ReorderWorkflowMediaRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after reordering media.

        Examples
        --------
        from fern.media import ReorderWorkflowMediaRequestMedia

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.reorder_workflow_media(
            workflow_id="workflow-example",
            media_id="media-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            artifact_ids=["artifactIds"],
            media=ReorderWorkflowMediaRequestMedia(
                revision=1,
            ),
        )
        """
        _response = self._raw_client.reorder_workflow_media(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            request_options=request_options,
        )
        return _response.data

    def select_workflow_media(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: SelectWorkflowMediaRequestMedia,
        selected: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Changes selected artifacts in the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : SelectWorkflowMediaRequestMedia

        selected : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after updating media selection.

        Examples
        --------
        from fern.media import SelectWorkflowMediaRequestMedia

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.media.select_workflow_media(
            workflow_id="workflow-example",
            media_id="media-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            artifact_ids=["artifactIds"],
            media=SelectWorkflowMediaRequestMedia(
                revision=1,
            ),
            selected=True,
        )
        """
        _response = self._raw_client.select_workflow_media(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            selected=selected,
            request_options=request_options,
        )
        return _response.data


class AsyncMediaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMediaClient
        """
        return self._raw_client

    async def attach_workflow_media(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        attachments: typing.Sequence[MediaAttachment],
        media: typing.Optional[MediaArtifactSetRef] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Attaches staged resources to the workflow's current media lineage.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        attachments : typing.Sequence[MediaAttachment]

        media : typing.Optional[MediaArtifactSetRef]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after attaching media.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MediaAttachment, WorkflowResourceRef

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.attach_workflow_media(
                workflow_id="workflow-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                attachments=[
                    MediaAttachment(
                        kind="kind",
                        purpose="purpose",
                        resource=WorkflowResourceRef(
                            id="id",
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.attach_workflow_media(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            attachments=attachments,
            media=media,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow_media_plan(
        self, workflow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MediaPlan:
        """
        Returns the safe media capture and artifact plan for the workflow.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaPlan
            Current media plan.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.get_workflow_media_plan(
                workflow_id="workflow-example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_media_plan(workflow_id, request_options=request_options)
        return _response.data

    async def preview_workflow_media_frame(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        timestamp_seconds: float,
        disc_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FramePreview:
        """
        Creates a non-authoritative frame preview at the requested timestamp.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        timestamp_seconds : float

        disc_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FramePreview
            Created frame preview metadata.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.preview_workflow_media_frame(
                workflow_id="workflow-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                timestamp_seconds=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_workflow_media_frame(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            timestamp_seconds=timestamp_seconds,
            disc_id=disc_id,
            request_options=request_options,
        )
        return _response.data

    async def open_workflow_media_preview(
        self, workflow_id: str, preview_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Streams a retained preview with its runtime image content type.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        preview_id : str
            Retained frame-preview identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Preview image bytes. Runtime content types include PNG, JPEG, and WebP.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.open_workflow_media_preview(
                workflow_id="workflowId",
                preview_id="previewId",
            )


        asyncio.run(main())
        """
        async with self._raw_client.open_workflow_media_preview(
            workflow_id, preview_id, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def stage_workflow_media_resource(
        self,
        workflow_id: str,
        *,
        if_match: str,
        file: core.File,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowResourceRef:
        """
        Stages one PNG, JPEG, or WebP resource of at most 20 MiB.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowResourceRef
            Staged workflow resource reference.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.stage_workflow_media_resource(
                workflow_id="workflow-example",
                if_match='"1"',
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stage_workflow_media_resource(
            workflow_id, if_match=if_match, file=file, request_options=request_options
        )
        return _response.data

    async def open_workflow_media_artifact(
        self,
        workflow_id: str,
        media_id: str,
        artifact_id: str,
        *,
        revision: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Streams an artifact from the exact requested media revision with its runtime image content type.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        artifact_id : str
            Opaque public artifact identifier.

        revision : int
            Exact positive revision of the route-bound media artifact set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Media artifact bytes. Runtime content types include PNG, JPEG, and WebP.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.open_workflow_media_artifact(
                workflow_id="workflowId",
                media_id="mediaId",
                artifact_id="artifactId",
                revision=1,
            )


        asyncio.run(main())
        """
        async with self._raw_client.open_workflow_media_artifact(
            workflow_id, media_id, artifact_id, revision=revision, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def delete_workflow_media(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: DeleteWorkflowMediaRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Deletes retained artifacts from the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : DeleteWorkflowMediaRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after deleting media.

        Examples
        --------
        import asyncio

        from fern.media import DeleteWorkflowMediaRequestMedia

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.delete_workflow_media(
                workflow_id="workflow-example",
                media_id="media-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                artifact_ids=["artifactIds"],
                media=DeleteWorkflowMediaRequestMedia(
                    revision=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflow_media(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            request_options=request_options,
        )
        return _response.data

    async def remove_workflow_hosted_images(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: RemoveWorkflowHostedImagesRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Removes hosted outcomes for selected route-bound media artifacts.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : RemoveWorkflowHostedImagesRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after removing hosted images.

        Examples
        --------
        import asyncio

        from fern.media import RemoveWorkflowHostedImagesRequestMedia

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.remove_workflow_hosted_images(
                workflow_id="workflow-example",
                media_id="media-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                artifact_ids=["artifactIds"],
                media=RemoveWorkflowHostedImagesRequestMedia(
                    revision=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_workflow_hosted_images(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            request_options=request_options,
        )
        return _response.data

    async def retry_workflow_image_host(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        host: str,
        media: RetryWorkflowImageHostRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts a durable retry for a prior image-hosting failure.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        host : str

        media : RetryWorkflowImageHostRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal image-hosting retry attached.

        Examples
        --------
        import asyncio

        from fern.media import RetryWorkflowImageHostRequestMedia

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.retry_workflow_image_host(
                workflow_id="workflow-example",
                media_id="media-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                artifact_ids=["artifactIds"],
                host="host",
                media=RetryWorkflowImageHostRequestMedia(
                    revision=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retry_workflow_image_host(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            host=host,
            media=media,
            request_options=request_options,
        )
        return _response.data

    async def upload_workflow_images(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        media: UploadWorkflowImagesRequestMedia,
        artifact_ids: typing.Optional[typing.Sequence[PublicResourceId]] = OMIT,
        host: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts durable image-hosting work for selected artifacts in the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        media : UploadWorkflowImagesRequestMedia

        artifact_ids : typing.Optional[typing.Sequence[PublicResourceId]]

        host : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state with the non-terminal image-hosting operation attached.

        Examples
        --------
        import asyncio

        from fern.media import UploadWorkflowImagesRequestMedia

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.upload_workflow_images(
                workflow_id="workflow-example",
                media_id="media-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                media=UploadWorkflowImagesRequestMedia(
                    revision=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_workflow_images(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            media=media,
            artifact_ids=artifact_ids,
            host=host,
            request_options=request_options,
        )
        return _response.data

    async def reorder_workflow_media(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: ReorderWorkflowMediaRequestMedia,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Establishes the exact artifact order for the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : ReorderWorkflowMediaRequestMedia

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after reordering media.

        Examples
        --------
        import asyncio

        from fern.media import ReorderWorkflowMediaRequestMedia

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.reorder_workflow_media(
                workflow_id="workflow-example",
                media_id="media-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                artifact_ids=["artifactIds"],
                media=ReorderWorkflowMediaRequestMedia(
                    revision=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reorder_workflow_media(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            request_options=request_options,
        )
        return _response.data

    async def select_workflow_media(
        self,
        workflow_id: str,
        media_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        artifact_ids: typing.Sequence[PublicResourceId],
        media: SelectWorkflowMediaRequestMedia,
        selected: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Changes selected artifacts in the route-bound media set.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        media_id : str
            Route-bound media artifact-set identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        artifact_ids : typing.Sequence[PublicResourceId]

        media : SelectWorkflowMediaRequestMedia

        selected : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after updating media selection.

        Examples
        --------
        import asyncio

        from fern.media import SelectWorkflowMediaRequestMedia

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.media.select_workflow_media(
                workflow_id="workflow-example",
                media_id="media-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                artifact_ids=["artifactIds"],
                media=SelectWorkflowMediaRequestMedia(
                    revision=1,
                ),
                selected=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.select_workflow_media(
            workflow_id,
            media_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            artifact_ids=artifact_ids,
            media=media,
            selected=selected,
            request_options=request_options,
        )
        return _response.data
