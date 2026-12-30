

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.accepted_thread import AcceptedThread
from ..types.created_cv import CreatedCv
from ..types.cv_summary import CvSummary
from ..types.job_spec import JobSpec
from ..types.ok_response import OkResponse
from ..types.render_bundle import RenderBundle
from ..types.review_bundle import ReviewBundle
from ..types.saved_review import SavedReview
from ..types.thread_decision import ThreadDecision
from .raw_client import AsyncRawCvClient, RawCvClient


OMIT = typing.cast(typing.Any, ...)


class CvClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCvClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCvClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCvClient
        """
        return self._raw_client

    def list_cvs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CvSummary]:
        """
        Every tailored CV in the workspace, newest first, as lightweight summaries for the dashboard
        list. Scoped to the path workspace (invariant 8); a non-member fails closed in the auth dep,
        never here.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CvSummary]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.list_cvs(
            workspace_id="workspace_id",
        )
        """
        _response = self._raw_client.list_cvs(workspace_id, request_options=request_options)
        return _response.data

    def create_cv(
        self, workspace_id: str, *, job_spec: JobSpec, request_options: typing.Optional[RequestOptions] = None
    ) -> CreatedCv:
        """
        Tailor the workspace's STORED master to the job, run the provenance gate, then persist
        (owner-only). The master is loaded server-side (invariant 2): provenance is grounded in stored
        truth, never client-supplied JSON. 404 if the owner hasn't saved a master yet.

        Parameters
        ----------
        workspace_id : str

        job_spec : JobSpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatedCv
            Successful Response

        Examples
        --------
        from fern import FernApi, JobSpec, Seniority, Tone

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.create_cv(
            workspace_id="workspace_id",
            job_spec=JobSpec(
                raw_text="rawText",
                seniority=Seniority.JUNIOR,
                title="title",
                tone=Tone.CORPORATE,
            ),
        )
        """
        _response = self._raw_client.create_cv(workspace_id, job_spec=job_spec, request_options=request_options)
        return _response.data

    def create_from_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreatedCv:
        """
        Build an AI-free **verbatim draft** from the workspace's stored master and persist it
        (owner-only). No provider key needed: every bullet is a verbatim copy of a master highlight, so
        the draft has zero net-new bullets and export is never blocked — the keyless path that closes
        the loop without a key. 404 if no master is stored yet.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatedCv
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.create_from_master(
            workspace_id="workspace_id",
        )
        """
        _response = self._raw_client.create_from_master(workspace_id, request_options=request_options)
        return _response.data

    def read_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderBundle:
        """
        The `{master, cv}` preview bundle. Not sign-off-gated — preview shows net-new bullets so
        the owner can decide; export (below) is what the sign-off gate blocks.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.read_cv(
            workspace_id="workspace_id",
            cv_id="cv_id",
        )
        """
        _response = self._raw_client.read_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    def delete_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OkResponse:
        """
        Owner deletes a tailored CV and its dashboard label. Unknown or cross-tenant id → **404**
        (the store filters on `(workspace_id, cv_id)`, so no other tenant's CV is reachable). Returns
        `200 {ok}` (not 204) so the shared `api()` client, which parses every body, doesn't throw.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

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
        client.cv.delete_cv(
            workspace_id="workspace_id",
            cv_id="cv_id",
        )
        """
        _response = self._raw_client.delete_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    def apply_corrections(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        threads: typing.Optional[typing.Sequence[AcceptedThread]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderBundle:
        """
        Owner applies accepted review threads as Corrector rewrites (dec #7). A cheap preflight
        rejects a stale/locked CV **before** the billed LLM; the Claude call then runs OUTSIDE any DB
        transaction (a session-free authoring runner + a committed preflight), and the short critical
        section guards + saves under the lock. v1 corrects only **bullet**-anchored threads (item /
        section / summary are advisory-only); the server trusts the client threads as INPUT only — the
        output structural guard + selective re-ground decide what persists (invariant 2). 404 unknown
        id; 409 stale / locked; 422 a structurally-invalid or blank/oversized correction, or no
        correctable bullet thread; 503 if the Anthropic tier/key is unset (preflight).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        threads : typing.Optional[typing.Sequence[AcceptedThread]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.apply_corrections(
            workspace_id="workspace_id",
            cv_id="cv_id",
            base_version=1,
        )
        """
        _response = self._raw_client.apply_corrections(
            workspace_id, cv_id, base_version=base_version, threads=threads, request_options=request_options
        )
        return _response.data

    def edit_bullet(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_id: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderBundle:
        """
        Owner edits one tailored bullet's text. The server re-grounds just that bullet (invariant 2):
        a grounded bullet stays grounded (verbatim→reworded), a net-new bullet stays gated. 422 for an
        unknown bullet id; 409 if the CV was changed concurrently (reload and retry).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_id : str

        text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.edit_bullet(
            workspace_id="workspace_id",
            cv_id="cv_id",
            base_version=1,
            bullet_id="bulletId",
            text="text",
        )
        """
        _response = self._raw_client.edit_bullet(
            workspace_id,
            cv_id,
            base_version=base_version,
            bullet_id=bullet_id,
            text=text,
            request_options=request_options,
        )
        return _response.data

    def export_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderBundle:
        """
        Gate-checked render bundle (invariant 2). 409 with the blocking bullet ids while any net-new
        bullet is unsigned; otherwise the `{master, cv}` cleared for render. Owner-only.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.export_cv(
            workspace_id="workspace_id",
            cv_id="cv_id",
        )
        """
        _response = self._raw_client.export_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    def read_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[SavedReview]:
        """
        The persisted latest review run for a CV (owner-only), or **200-null** when none is stored
        (ADR 0013). Deliberately NOT 404: the rehydrate probe fires on every workspace mount, and a 404
        would reintroduce the console noise. A stored bundle that no longer validates against the
        current `ReviewBundle` (a schema skew — `CamelModel` is `extra="forbid"`) also reads as
        **200-null** with a warning, so a contract change self-heals as "no review" instead of a 500.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SavedReview]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.read_review(
            workspace_id="workspace_id",
            cv_id="cv_id",
        )
        """
        _response = self._raw_client.read_review(workspace_id, cv_id, request_options=request_options)
        return _response.data

    def review_cv(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReviewBundle:
        """
        Run the AI review panel over a stored CV (owner-only) — Editor / Fact-Checker / Spotter and,
        when the CV targets a job, the Gatekeeper. The CV + its stored master + `JobSpec` load
        server-side (invariants 2 & 8); the adjudicators read the `TailoredCV` JSON (ADR 0010). A
        no-job draft runs only the job-independent agents (Fact-Checker + Spotter), so `gatekeeper` /
        `editor` stay null. With `Accept: text/event-stream` the panel STREAMS per-agent SSE
        (`AgentStarted` / `AgentReport` / `AgentDone`, terminal `RunDone`); otherwise it blocks and
        returns the full `ReviewBundle`. **Advisory** — nothing here gates export (invariant 2); only
        sign-off does. Provider config (unset tier / missing key) → 503 preflight; a per-agent in-flight
        failure DEGRADES (it lands in `failures` / an `AgentDone(ok=false)`), it never fails the request
        (invariant 5 is met by surfacing it explicitly, not by an HTTP error).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReviewBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.review_cv(
            workspace_id="workspace_id",
            cv_id="cv_id",
            base_version=1,
        )
        """
        _response = self._raw_client.review_cv(
            workspace_id, cv_id, base_version=base_version, request_options=request_options
        )
        return _response.data

    def clear_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OkResponse:
        """
        Owner clears the persisted review for a CV (the "Clear review" action): wipe the run + its
        per-finding decisions so the panel/diff reset. Idempotent — `delete_review` is 0-row-safe, so a
        second clear (or clearing a never-reviewed CV) is a **200 no-op**, never a 404. Needs a
        commit: `delete_review` rides the caller's transaction (like the GET's orphan-delete).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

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
        client.cv.clear_review(
            workspace_id="workspace_id",
            cv_id="cv_id",
        )
        """
        _response = self._raw_client.clear_review(workspace_id, cv_id, request_options=request_options)
        return _response.data

    def set_review_decisions(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        cv_version: int,
        decisions: typing.Dict[str, ThreadDecision],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OkResponse:
        """
        Persist the owner's WHOLE per-finding decisions snapshot for a stored review (owner-only,
        ADR 0013) — whole-snapshot last-write-wins at the same review version (invariant 7). **404**
        (`ReviewNotFound`) if no review is stored; **409** (`ReviewVersionConflict`) if the stored
        review is a different CV version than the client shows (it was re-run since) — the server-side
        defense against a stale writer; **422** if the body is over bounds (≤512 entries, ≤512
        chars/key).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        cv_version : int

        decisions : typing.Dict[str, ThreadDecision]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OkResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, ThreadDecision

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.set_review_decisions(
            workspace_id="workspace_id",
            cv_id="cv_id",
            cv_version=1,
            decisions={"key": ThreadDecision.ACCEPTED},
        )
        """
        _response = self._raw_client.set_review_decisions(
            workspace_id, cv_id, cv_version=cv_version, decisions=decisions, request_options=request_options
        )
        return _response.data

    def sign_off(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderBundle:
        """
        Owner approves net-new bullets, clearing `needsSignoff` (idempotent). Unblocks export.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.cv.sign_off(
            workspace_id="workspace_id",
            cv_id="cv_id",
            base_version=1,
            bullet_ids=["bulletIds"],
        )
        """
        _response = self._raw_client.sign_off(
            workspace_id, cv_id, base_version=base_version, bullet_ids=bullet_ids, request_options=request_options
        )
        return _response.data


class AsyncCvClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCvClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCvClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCvClient
        """
        return self._raw_client

    async def list_cvs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CvSummary]:
        """
        Every tailored CV in the workspace, newest first, as lightweight summaries for the dashboard
        list. Scoped to the path workspace (invariant 8); a non-member fails closed in the auth dep,
        never here.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CvSummary]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.list_cvs(
                workspace_id="workspace_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_cvs(workspace_id, request_options=request_options)
        return _response.data

    async def create_cv(
        self, workspace_id: str, *, job_spec: JobSpec, request_options: typing.Optional[RequestOptions] = None
    ) -> CreatedCv:
        """
        Tailor the workspace's STORED master to the job, run the provenance gate, then persist
        (owner-only). The master is loaded server-side (invariant 2): provenance is grounded in stored
        truth, never client-supplied JSON. 404 if the owner hasn't saved a master yet.

        Parameters
        ----------
        workspace_id : str

        job_spec : JobSpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatedCv
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, JobSpec, Seniority, Tone

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.create_cv(
                workspace_id="workspace_id",
                job_spec=JobSpec(
                    raw_text="rawText",
                    seniority=Seniority.JUNIOR,
                    title="title",
                    tone=Tone.CORPORATE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cv(workspace_id, job_spec=job_spec, request_options=request_options)
        return _response.data

    async def create_from_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreatedCv:
        """
        Build an AI-free **verbatim draft** from the workspace's stored master and persist it
        (owner-only). No provider key needed: every bullet is a verbatim copy of a master highlight, so
        the draft has zero net-new bullets and export is never blocked — the keyless path that closes
        the loop without a key. 404 if no master is stored yet.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatedCv
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.create_from_master(
                workspace_id="workspace_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_from_master(workspace_id, request_options=request_options)
        return _response.data

    async def read_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderBundle:
        """
        The `{master, cv}` preview bundle. Not sign-off-gated — preview shows net-new bullets so
        the owner can decide; export (below) is what the sign-off gate blocks.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.read_cv(
                workspace_id="workspace_id",
                cv_id="cv_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    async def delete_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OkResponse:
        """
        Owner deletes a tailored CV and its dashboard label. Unknown or cross-tenant id → **404**
        (the store filters on `(workspace_id, cv_id)`, so no other tenant's CV is reachable). Returns
        `200 {ok}` (not 204) so the shared `api()` client, which parses every body, doesn't throw.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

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
            await client.cv.delete_cv(
                workspace_id="workspace_id",
                cv_id="cv_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    async def apply_corrections(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        threads: typing.Optional[typing.Sequence[AcceptedThread]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderBundle:
        """
        Owner applies accepted review threads as Corrector rewrites (dec #7). A cheap preflight
        rejects a stale/locked CV **before** the billed LLM; the Claude call then runs OUTSIDE any DB
        transaction (a session-free authoring runner + a committed preflight), and the short critical
        section guards + saves under the lock. v1 corrects only **bullet**-anchored threads (item /
        section / summary are advisory-only); the server trusts the client threads as INPUT only — the
        output structural guard + selective re-ground decide what persists (invariant 2). 404 unknown
        id; 409 stale / locked; 422 a structurally-invalid or blank/oversized correction, or no
        correctable bullet thread; 503 if the Anthropic tier/key is unset (preflight).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        threads : typing.Optional[typing.Sequence[AcceptedThread]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.apply_corrections(
                workspace_id="workspace_id",
                cv_id="cv_id",
                base_version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_corrections(
            workspace_id, cv_id, base_version=base_version, threads=threads, request_options=request_options
        )
        return _response.data

    async def edit_bullet(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_id: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderBundle:
        """
        Owner edits one tailored bullet's text. The server re-grounds just that bullet (invariant 2):
        a grounded bullet stays grounded (verbatim→reworded), a net-new bullet stays gated. 422 for an
        unknown bullet id; 409 if the CV was changed concurrently (reload and retry).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_id : str

        text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.edit_bullet(
                workspace_id="workspace_id",
                cv_id="cv_id",
                base_version=1,
                bullet_id="bulletId",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_bullet(
            workspace_id,
            cv_id,
            base_version=base_version,
            bullet_id=bullet_id,
            text=text,
            request_options=request_options,
        )
        return _response.data

    async def export_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderBundle:
        """
        Gate-checked render bundle (invariant 2). 409 with the blocking bullet ids while any net-new
        bullet is unsigned; otherwise the `{master, cv}` cleared for render. Owner-only.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.export_cv(
                workspace_id="workspace_id",
                cv_id="cv_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_cv(workspace_id, cv_id, request_options=request_options)
        return _response.data

    async def read_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[SavedReview]:
        """
        The persisted latest review run for a CV (owner-only), or **200-null** when none is stored
        (ADR 0013). Deliberately NOT 404: the rehydrate probe fires on every workspace mount, and a 404
        would reintroduce the console noise. A stored bundle that no longer validates against the
        current `ReviewBundle` (a schema skew — `CamelModel` is `extra="forbid"`) also reads as
        **200-null** with a warning, so a contract change self-heals as "no review" instead of a 500.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SavedReview]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.read_review(
                workspace_id="workspace_id",
                cv_id="cv_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_review(workspace_id, cv_id, request_options=request_options)
        return _response.data

    async def review_cv(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReviewBundle:
        """
        Run the AI review panel over a stored CV (owner-only) — Editor / Fact-Checker / Spotter and,
        when the CV targets a job, the Gatekeeper. The CV + its stored master + `JobSpec` load
        server-side (invariants 2 & 8); the adjudicators read the `TailoredCV` JSON (ADR 0010). A
        no-job draft runs only the job-independent agents (Fact-Checker + Spotter), so `gatekeeper` /
        `editor` stay null. With `Accept: text/event-stream` the panel STREAMS per-agent SSE
        (`AgentStarted` / `AgentReport` / `AgentDone`, terminal `RunDone`); otherwise it blocks and
        returns the full `ReviewBundle`. **Advisory** — nothing here gates export (invariant 2); only
        sign-off does. Provider config (unset tier / missing key) → 503 preflight; a per-agent in-flight
        failure DEGRADES (it lands in `failures` / an `AgentDone(ok=false)`), it never fails the request
        (invariant 5 is met by surfacing it explicitly, not by an HTTP error).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReviewBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.review_cv(
                workspace_id="workspace_id",
                cv_id="cv_id",
                base_version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.review_cv(
            workspace_id, cv_id, base_version=base_version, request_options=request_options
        )
        return _response.data

    async def clear_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OkResponse:
        """
        Owner clears the persisted review for a CV (the "Clear review" action): wipe the run + its
        per-finding decisions so the panel/diff reset. Idempotent — `delete_review` is 0-row-safe, so a
        second clear (or clearing a never-reviewed CV) is a **200 no-op**, never a 404. Needs a
        commit: `delete_review` rides the caller's transaction (like the GET's orphan-delete).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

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
            await client.cv.clear_review(
                workspace_id="workspace_id",
                cv_id="cv_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_review(workspace_id, cv_id, request_options=request_options)
        return _response.data

    async def set_review_decisions(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        cv_version: int,
        decisions: typing.Dict[str, ThreadDecision],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OkResponse:
        """
        Persist the owner's WHOLE per-finding decisions snapshot for a stored review (owner-only,
        ADR 0013) — whole-snapshot last-write-wins at the same review version (invariant 7). **404**
        (`ReviewNotFound`) if no review is stored; **409** (`ReviewVersionConflict`) if the stored
        review is a different CV version than the client shows (it was re-run since) — the server-side
        defense against a stale writer; **422** if the body is over bounds (≤512 entries, ≤512
        chars/key).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        cv_version : int

        decisions : typing.Dict[str, ThreadDecision]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OkResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ThreadDecision

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.set_review_decisions(
                workspace_id="workspace_id",
                cv_id="cv_id",
                cv_version=1,
                decisions={"key": ThreadDecision.ACCEPTED},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_review_decisions(
            workspace_id, cv_id, cv_version=cv_version, decisions=decisions, request_options=request_options
        )
        return _response.data

    async def sign_off(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderBundle:
        """
        Owner approves net-new bullets, clearing `needsSignoff` (idempotent). Unblocks export.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.cv.sign_off(
                workspace_id="workspace_id",
                cv_id="cv_id",
                base_version=1,
                bullet_ids=["bulletIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_off(
            workspace_id, cv_id, base_version=base_version, bullet_ids=bullet_ids, request_options=request_options
        )
        return _response.data
