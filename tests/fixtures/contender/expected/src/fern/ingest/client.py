

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.apply_result import ApplyResult
from ..types.bulk_decide_item import BulkDecideItem
from ..types.ingest_source_type import IngestSourceType
from ..types.ingestion_run import IngestionRun
from ..types.ingestion_run_bundle import IngestionRunBundle
from ..types.proposal_action import ProposalAction
from ..types.proposal_content import ProposalContent
from .raw_client import AsyncRawIngestClient, RawIngestClient


OMIT = typing.cast(typing.Any, ...)


class IngestClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIngestClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIngestClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIngestClient
        """
        return self._raw_client

    def list_ingest_runs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IngestionRun]:
        """
        Runs newest-first — the recovery / history surface (a dropped upload is reachable here).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IngestionRun]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.list_ingest_runs(
            workspace_id="workspace_id",
        )
        """
        _response = self._raw_client.list_ingest_runs(workspace_id, request_options=request_options)
        return _response.data

    def start_ingest(
        self,
        workspace_id: str,
        *,
        text: str,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Paste a CV / LinkedIn document → run the Extractor → reviewable net-new proposals. With
        `Accept: text/event-stream` the same synchronous run is streamed as per-agent SSE progress
        (ending in `RunDone{resultRef}`, then the client reloads the bundle); otherwise it blocks and
        returns the bundle. See `_prepare_run` / `_execute_run` for the run-row-first / mark-failed /
        409 / 503 semantics.

        Parameters
        ----------
        workspace_id : str

        text : str

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.start_ingest(
            workspace_id="workspace_id",
            text="text",
        )
        """
        _response = self._raw_client.start_ingest(
            workspace_id, text=text, source_type=source_type, request_options=request_options
        )
        return _response.data

    def start_ingest_file(
        self,
        workspace_id: str,
        *,
        file: core.File,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Upload a PDF (a CV, or a LinkedIn 'Save to PDF' export) → extract natively via Claude's
        document block (ADR 0007) → reviewable net-new proposals. pypdf supplies the stored text copy
        and the byte/page guard (413/422); the run then proceeds as the paste path (with the native
        text-only fallback), blocking or — with `Accept: text/event-stream` — streamed as SSE progress.
        Owner-only; `sourceType=pasted` belongs to the text route (422).

        Parameters
        ----------
        workspace_id : str

        file : core.File
            See core.File for more documentation

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.start_ingest_file(
            workspace_id="workspace_id",
        )
        """
        _response = self._raw_client.start_ingest_file(
            workspace_id, file=file, source_type=source_type, request_options=request_options
        )
        return _response.data

    def get_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IngestionRunBundle:
        """
        The run + proposals (reload-safe, deep-linkable). Unknown / cross-tenant id → 404.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.get_ingest_run(
            workspace_id="workspace_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.get_ingest_run(workspace_id, run_id, request_options=request_options)
        return _response.data

    def apply_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplyResult:
        """
        Apply the accepted proposals to the master under the advisory lock. 409 if the master changed
        since the run started (staleness); 422 if the result isn't a valid master (e.g. first-run
        identity
        incomplete); partial — conflicts are reported, the rest still lands.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplyResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.apply_ingest_run(
            workspace_id="workspace_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.apply_ingest_run(workspace_id, run_id, request_options=request_options)
        return _response.data

    def bulk_decide_proposals(
        self,
        workspace_id: str,
        run_id: str,
        *,
        action: ProposalAction,
        items: typing.Sequence[BulkDecideItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Bulk accept/decline. The server only flips proposals that are genuinely still pending, and on
        accept ("Add all new items") only `net-new` ones — so the client's list can't widen the gate
        (invariant 2). Unknown id → 404; an enrich/correction in an accept → 422; stale item → 409.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        action : ProposalAction

        items : typing.Sequence[BulkDecideItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        from fern import BulkDecideItem, FernApi, ProposalAction

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.bulk_decide_proposals(
            workspace_id="workspace_id",
            run_id="run_id",
            action=ProposalAction.ACCEPT,
            items=[
                BulkDecideItem(
                    base_version=1,
                    proposal_id="proposalId",
                )
            ],
        )
        """
        _response = self._raw_client.bulk_decide_proposals(
            workspace_id, run_id, action=action, items=items, request_options=request_options
        )
        return _response.data

    def discard_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IngestionRun:
        """
        Abandon a run — the escape hatch from a wedged/unwanted run, freeing the workspace.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRun
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.discard_ingest_run(
            workspace_id="workspace_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.discard_ingest_run(workspace_id, run_id, request_options=request_options)
        return _response.data

    def decide_proposal(
        self,
        workspace_id: str,
        run_id: str,
        proposal_id: str,
        *,
        action: ProposalAction,
        base_version: int,
        edited: typing.Optional[ProposalContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Accept / decline / edit one proposal (optimistic-locked on its version → 409 if stale).

        Parameters
        ----------
        workspace_id : str

        run_id : str

        proposal_id : str

        action : ProposalAction

        base_version : int

        edited : typing.Optional[ProposalContent]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        from fern import FernApi, ProposalAction

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ingest.decide_proposal(
            workspace_id="workspace_id",
            run_id="run_id",
            proposal_id="proposal_id",
            action=ProposalAction.ACCEPT,
            base_version=1,
        )
        """
        _response = self._raw_client.decide_proposal(
            workspace_id,
            run_id,
            proposal_id,
            action=action,
            base_version=base_version,
            edited=edited,
            request_options=request_options,
        )
        return _response.data


class AsyncIngestClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIngestClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIngestClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIngestClient
        """
        return self._raw_client

    async def list_ingest_runs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IngestionRun]:
        """
        Runs newest-first — the recovery / history surface (a dropped upload is reachable here).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IngestionRun]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.list_ingest_runs(
                workspace_id="workspace_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_ingest_runs(workspace_id, request_options=request_options)
        return _response.data

    async def start_ingest(
        self,
        workspace_id: str,
        *,
        text: str,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Paste a CV / LinkedIn document → run the Extractor → reviewable net-new proposals. With
        `Accept: text/event-stream` the same synchronous run is streamed as per-agent SSE progress
        (ending in `RunDone{resultRef}`, then the client reloads the bundle); otherwise it blocks and
        returns the bundle. See `_prepare_run` / `_execute_run` for the run-row-first / mark-failed /
        409 / 503 semantics.

        Parameters
        ----------
        workspace_id : str

        text : str

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.start_ingest(
                workspace_id="workspace_id",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_ingest(
            workspace_id, text=text, source_type=source_type, request_options=request_options
        )
        return _response.data

    async def start_ingest_file(
        self,
        workspace_id: str,
        *,
        file: core.File,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Upload a PDF (a CV, or a LinkedIn 'Save to PDF' export) → extract natively via Claude's
        document block (ADR 0007) → reviewable net-new proposals. pypdf supplies the stored text copy
        and the byte/page guard (413/422); the run then proceeds as the paste path (with the native
        text-only fallback), blocking or — with `Accept: text/event-stream` — streamed as SSE progress.
        Owner-only; `sourceType=pasted` belongs to the text route (422).

        Parameters
        ----------
        workspace_id : str

        file : core.File
            See core.File for more documentation

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.start_ingest_file(
                workspace_id="workspace_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_ingest_file(
            workspace_id, file=file, source_type=source_type, request_options=request_options
        )
        return _response.data

    async def get_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IngestionRunBundle:
        """
        The run + proposals (reload-safe, deep-linkable). Unknown / cross-tenant id → 404.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.get_ingest_run(
                workspace_id="workspace_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ingest_run(workspace_id, run_id, request_options=request_options)
        return _response.data

    async def apply_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplyResult:
        """
        Apply the accepted proposals to the master under the advisory lock. 409 if the master changed
        since the run started (staleness); 422 if the result isn't a valid master (e.g. first-run
        identity
        incomplete); partial — conflicts are reported, the rest still lands.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplyResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.apply_ingest_run(
                workspace_id="workspace_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_ingest_run(workspace_id, run_id, request_options=request_options)
        return _response.data

    async def bulk_decide_proposals(
        self,
        workspace_id: str,
        run_id: str,
        *,
        action: ProposalAction,
        items: typing.Sequence[BulkDecideItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Bulk accept/decline. The server only flips proposals that are genuinely still pending, and on
        accept ("Add all new items") only `net-new` ones — so the client's list can't widen the gate
        (invariant 2). Unknown id → 404; an enrich/correction in an accept → 422; stale item → 409.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        action : ProposalAction

        items : typing.Sequence[BulkDecideItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BulkDecideItem, ProposalAction

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.bulk_decide_proposals(
                workspace_id="workspace_id",
                run_id="run_id",
                action=ProposalAction.ACCEPT,
                items=[
                    BulkDecideItem(
                        base_version=1,
                        proposal_id="proposalId",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_decide_proposals(
            workspace_id, run_id, action=action, items=items, request_options=request_options
        )
        return _response.data

    async def discard_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IngestionRun:
        """
        Abandon a run — the escape hatch from a wedged/unwanted run, freeing the workspace.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRun
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.discard_ingest_run(
                workspace_id="workspace_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.discard_ingest_run(workspace_id, run_id, request_options=request_options)
        return _response.data

    async def decide_proposal(
        self,
        workspace_id: str,
        run_id: str,
        proposal_id: str,
        *,
        action: ProposalAction,
        base_version: int,
        edited: typing.Optional[ProposalContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IngestionRunBundle:
        """
        Accept / decline / edit one proposal (optimistic-locked on its version → 409 if stale).

        Parameters
        ----------
        workspace_id : str

        run_id : str

        proposal_id : str

        action : ProposalAction

        base_version : int

        edited : typing.Optional[ProposalContent]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IngestionRunBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ProposalAction

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ingest.decide_proposal(
                workspace_id="workspace_id",
                run_id="run_id",
                proposal_id="proposal_id",
                action=ProposalAction.ACCEPT,
                base_version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.decide_proposal(
            workspace_id,
            run_id,
            proposal_id,
            action=action,
            base_version=base_version,
            edited=edited,
            request_options=request_options,
        )
        return _response.data
