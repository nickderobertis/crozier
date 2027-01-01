

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.release_workflow_current import ReleaseWorkflowCurrent
from ..types.required_action_answer import RequiredActionAnswer
from ..types.tracker_approval import TrackerApproval
from ..types.tracker_id import TrackerId
from ..types.upload_approval import UploadApproval
from ..types.workflow_authority import WorkflowAuthority
from ..types.workflow_goal import WorkflowGoal
from ..types.workflow_intent import WorkflowIntent
from .raw_client import AsyncRawWorkflowClient, RawWorkflowClient


OMIT = typing.cast(typing.Any, ...)


class WorkflowClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkflowClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkflowClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkflowClient
        """
        return self._raw_client

    def continue_workflow(
        self,
        *,
        idempotency_key: str,
        goal: WorkflowGoal,
        intent: WorkflowIntent,
        answers: typing.Optional[typing.Sequence[RequiredActionAnswer]] = OMIT,
        approval: typing.Optional[UploadApproval] = OMIT,
        authority: typing.Optional[WorkflowAuthority] = OMIT,
        tracker_approval: typing.Optional[TrackerApproval] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts a workflow or advances an existing owner-scoped workflow toward the requested goal.

        Parameters
        ----------
        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        goal : WorkflowGoal

        intent : WorkflowIntent

        answers : typing.Optional[typing.Sequence[RequiredActionAnswer]]

        approval : typing.Optional[UploadApproval]

        authority : typing.Optional[WorkflowAuthority]

        tracker_approval : typing.Optional[TrackerApproval]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow already reached a terminal result for the requested goal.

        Examples
        --------
        from fern import (
            ExternalIdOverrides,
            FernApi,
            MetadataOverrides,
            PlaylistInstruction,
            ReleaseFactInstructions,
            ReleaseNameOverrides,
            WorkflowAuthority,
            WorkflowIntent,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow.continue_workflow(
            idempotency_key="example-command-001",
            authority=WorkflowAuthority(
                expected_revision=1,
                workflow_id="workflow-example",
            ),
            goal="prepared",
            intent=WorkflowIntent(
                fact_instructions=ReleaseFactInstructions(
                    bluray_release_id="BlurayReleaseID",
                    identity=ExternalIdOverrides(),
                    metadata=MetadataOverrides(),
                    playlist=PlaylistInstruction(
                        selected=["Selected"],
                        set_=True,
                        use_all=True,
                    ),
                    release_name=ReleaseNameOverrides(),
                    source_lookup="SourceLookup",
                    tracker_i_ds={"key": "value"},
                ),
            ),
        )
        """
        _response = self._raw_client.continue_workflow(
            idempotency_key=idempotency_key,
            goal=goal,
            intent=intent,
            answers=answers,
            approval=approval,
            authority=authority,
            tracker_approval=tracker_approval,
            request_options=request_options,
        )
        return _response.data

    def get_workflow(
        self, workflow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseWorkflowCurrent:
        """
        Returns the authoritative owner-scoped workflow and retained stage snapshots.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Current workflow state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow.get_workflow(
            workflow_id="workflow-example",
        )
        """
        _response = self._raw_client.get_workflow(workflow_id, request_options=request_options)
        return _response.data

    def cancel_workflow(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Cancels the current workflow using exact revision and idempotency authority.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Canceled workflow state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow.cancel_workflow(
            workflow_id="workflow-example",
            if_match='"1"',
            idempotency_key="example-command-001",
        )
        """
        _response = self._raw_client.cancel_workflow(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def invalidate_workflow_trackers(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        reason: str,
        tracker_ids: typing.Sequence[TrackerId],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Invalidates selected tracker projections and their dependent workflow state.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        reason : str

        tracker_ids : typing.Sequence[TrackerId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after tracker invalidation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow.invalidate_workflow_trackers(
            workflow_id="workflow-example",
            if_match='"1"',
            idempotency_key="example-command-001",
            reason="reason",
            tracker_ids=["trackerIds"],
        )
        """
        _response = self._raw_client.invalidate_workflow_trackers(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            reason=reason,
            tracker_ids=tracker_ids,
            request_options=request_options,
        )
        return _response.data


class AsyncWorkflowClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkflowClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkflowClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkflowClient
        """
        return self._raw_client

    async def continue_workflow(
        self,
        *,
        idempotency_key: str,
        goal: WorkflowGoal,
        intent: WorkflowIntent,
        answers: typing.Optional[typing.Sequence[RequiredActionAnswer]] = OMIT,
        approval: typing.Optional[UploadApproval] = OMIT,
        authority: typing.Optional[WorkflowAuthority] = OMIT,
        tracker_approval: typing.Optional[TrackerApproval] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Starts a workflow or advances an existing owner-scoped workflow toward the requested goal.

        Parameters
        ----------
        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        goal : WorkflowGoal

        intent : WorkflowIntent

        answers : typing.Optional[typing.Sequence[RequiredActionAnswer]]

        approval : typing.Optional[UploadApproval]

        authority : typing.Optional[WorkflowAuthority]

        tracker_approval : typing.Optional[TrackerApproval]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow already reached a terminal result for the requested goal.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ExternalIdOverrides,
            MetadataOverrides,
            PlaylistInstruction,
            ReleaseFactInstructions,
            ReleaseNameOverrides,
            WorkflowAuthority,
            WorkflowIntent,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow.continue_workflow(
                idempotency_key="example-command-001",
                authority=WorkflowAuthority(
                    expected_revision=1,
                    workflow_id="workflow-example",
                ),
                goal="prepared",
                intent=WorkflowIntent(
                    fact_instructions=ReleaseFactInstructions(
                        bluray_release_id="BlurayReleaseID",
                        identity=ExternalIdOverrides(),
                        metadata=MetadataOverrides(),
                        playlist=PlaylistInstruction(
                            selected=["Selected"],
                            set_=True,
                            use_all=True,
                        ),
                        release_name=ReleaseNameOverrides(),
                        source_lookup="SourceLookup",
                        tracker_i_ds={"key": "value"},
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.continue_workflow(
            idempotency_key=idempotency_key,
            goal=goal,
            intent=intent,
            answers=answers,
            approval=approval,
            authority=authority,
            tracker_approval=tracker_approval,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow(
        self, workflow_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseWorkflowCurrent:
        """
        Returns the authoritative owner-scoped workflow and retained stage snapshots.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Current workflow state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow.get_workflow(
                workflow_id="workflow-example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow(workflow_id, request_options=request_options)
        return _response.data

    async def cancel_workflow(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Cancels the current workflow using exact revision and idempotency authority.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Canceled workflow state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow.cancel_workflow(
                workflow_id="workflow-example",
                if_match='"1"',
                idempotency_key="example-command-001",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_workflow(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def invalidate_workflow_trackers(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        reason: str,
        tracker_ids: typing.Sequence[TrackerId],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Invalidates selected tracker projections and their dependent workflow state.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        reason : str

        tracker_ids : typing.Sequence[TrackerId]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after tracker invalidation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow.invalidate_workflow_trackers(
                workflow_id="workflow-example",
                if_match='"1"',
                idempotency_key="example-command-001",
                reason="reason",
                tracker_ids=["trackerIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invalidate_workflow_trackers(
            workflow_id,
            if_match=if_match,
            idempotency_key=idempotency_key,
            reason=reason,
            tracker_ids=tracker_ids,
            request_options=request_options,
        )
        return _response.data
