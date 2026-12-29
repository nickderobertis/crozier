

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.brain_claim_list_response import BrainClaimListResponse
from ..types.brain_claim_response import BrainClaimResponse
from ..types.brain_contradiction_decision_response import BrainContradictionDecisionResponse
from ..types.brain_contradiction_list_response import BrainContradictionListResponse
from ..types.brain_dream_response import BrainDreamResponse
from ..types.brain_health_response import BrainHealthResponse
from ..types.brain_merge_result_response import BrainMergeResultResponse
from ..types.brain_merge_suggestion_list_response import BrainMergeSuggestionListResponse
from ..types.brain_object_list_response import BrainObjectListResponse
from ..types.brain_object_show_response import BrainObjectShowResponse
from ..types.brain_object_summary_response import BrainObjectSummaryResponse
from ..types.brain_object_types_response import BrainObjectTypesResponse
from ..types.brain_object_versions_response import BrainObjectVersionsResponse
from ..types.brain_promotion_result_response import BrainPromotionResultResponse
from ..types.brain_search_preview_response import BrainSearchPreviewResponse
from ..types.brain_source_archive_response import BrainSourceArchiveResponse
from ..types.brain_source_create_response import BrainSourceCreateResponse
from ..types.brain_source_learn_response import BrainSourceLearnResponse
from ..types.brain_source_list_response import BrainSourceListResponse
from ..types.brain_suggestion_list_response import BrainSuggestionListResponse
from .raw_client import AsyncRawBrainClient, RawBrainClient
from .types.brain_contradiction_decide_request_status import BrainContradictionDecideRequestStatus
from .types.brain_merge_suggestion_decide_request_decision import BrainMergeSuggestionDecideRequestDecision
from .types.brain_search_preview_request_disclosure_mode import BrainSearchPreviewRequestDisclosureMode
from .types.brain_source_create_request_kind import BrainSourceCreateRequestKind
from .types.brain_suggestion_decide_request_decision import BrainSuggestionDecideRequestDecision
from .types.brain_take_resolve_request_resolved_quality import BrainTakeResolveRequestResolvedQuality


OMIT = typing.cast(typing.Any, ...)


class BrainClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBrainClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBrainClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBrainClient
        """
        return self._raw_client

    def ankole_web_brain_controller_list_merge_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainMergeSuggestionListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainMergeSuggestionListResponse
            Merge suggestions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_list_merge_suggestions()
        """
        _response = self._raw_client.ankole_web_brain_controller_list_merge_suggestions(
            status=status, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_resolve_take(
        self,
        claim_id: str,
        *,
        resolved_quality: BrainTakeResolveRequestResolvedQuality,
        resolution_provenance: typing.Optional[str] = OMIT,
        resolved_outcome: typing.Optional[bool] = OMIT,
        resolved_unit: typing.Optional[str] = OMIT,
        resolved_value: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainClaimResponse:
        """
        Parameters
        ----------
        claim_id : str


        resolved_quality : BrainTakeResolveRequestResolvedQuality

        resolution_provenance : typing.Optional[str]

        resolved_outcome : typing.Optional[bool]

        resolved_unit : typing.Optional[str]

        resolved_value : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimResponse
            Claim

        Examples
        --------
        from fern.brain import BrainTakeResolveRequestResolvedQuality

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_resolve_take(
            claim_id="claim_id",
            resolved_quality=BrainTakeResolveRequestResolvedQuality.CORRECT,
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_resolve_take(
            claim_id,
            resolved_quality=resolved_quality,
            resolution_provenance=resolution_provenance,
            resolved_outcome=resolved_outcome,
            resolved_unit=resolved_unit,
            resolved_value=resolved_value,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_brain_controller_forget_claim(
        self, claim_id: str, *, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainClaimResponse:
        """
        Parameters
        ----------
        claim_id : str


        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimResponse
            Claim

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_forget_claim(
            claim_id="claim_id",
            reason="reason",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_forget_claim(
            claim_id, reason=reason, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_list_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSuggestionListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSuggestionListResponse
            Suggestions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_list_suggestions()
        """
        _response = self._raw_client.ankole_web_brain_controller_list_suggestions(
            status=status, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_fork_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_fork_object(
            slug="slug",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_fork_object(slug=slug, request_options=request_options)
        return _response.data

    def ankole_web_brain_controller_forget_object(
        self, *, reason: str, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        reason : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_forget_object(
            reason="reason",
            slug="slug",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_forget_object(
            reason=reason, slug=slug, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_search_preview(
        self,
        *,
        principal_uid: str,
        query: str,
        asker_uid: typing.Optional[str] = OMIT,
        disclosure_mode: typing.Optional[BrainSearchPreviewRequestDisclosureMode] = OMIT,
        present_uids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainSearchPreviewResponse:
        """
        Parameters
        ----------
        principal_uid : str

        query : str

        asker_uid : typing.Optional[str]

        disclosure_mode : typing.Optional[BrainSearchPreviewRequestDisclosureMode]

        present_uids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSearchPreviewResponse
            Result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_search_preview(
            principal_uid="principal_uid",
            query="query",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_search_preview(
            principal_uid=principal_uid,
            query=query,
            asker_uid=asker_uid,
            disclosure_mode=disclosure_mode,
            present_uids=present_uids,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_brain_controller_update_source(
        self,
        source_id: str,
        *,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainSourceCreateResponse:
        """
        Parameters
        ----------
        source_id : str


        default_audience_scope : typing.Optional[str]
            Applies when a conversation first enters Brain. Null keeps it private to the submitting Human. Existing conversations keep their audience.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceCreateResponse
            Source

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_update_source(
            source_id="source_id",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_update_source(
            source_id, default_audience_scope=default_audience_scope, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_list_sources(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSourceListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceListResponse
            Sources

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_list_sources()
        """
        _response = self._raw_client.ankole_web_brain_controller_list_sources(request_options=request_options)
        return _response.data

    def ankole_web_brain_controller_create_source(
        self,
        *,
        kind: BrainSourceCreateRequestKind,
        name: str,
        upstream_id: str,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainSourceCreateResponse:
        """
        Parameters
        ----------
        kind : BrainSourceCreateRequestKind

        name : str

        upstream_id : str

        config : typing.Optional[typing.Dict[str, typing.Any]]

        default_audience_scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceCreateResponse
            Source

        Examples
        --------
        from fern.brain import BrainSourceCreateRequestKind

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_create_source(
            kind=BrainSourceCreateRequestKind.FILE,
            name="name",
            upstream_id="upstream_id",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_create_source(
            kind=kind,
            name=name,
            upstream_id=upstream_id,
            config=config,
            default_audience_scope=default_audience_scope,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_brain_controller_restore_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_restore_object(
            slug="slug",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_restore_object(
            slug=slug, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainHealthResponse
            Health

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_health()
        """
        _response = self._raw_client.ankole_web_brain_controller_health(request_options=request_options)
        return _response.data

    def ankole_web_brain_controller_supersede_claim(
        self,
        claim_id: str,
        *,
        claim: str,
        audience_scope: typing.Optional[str] = OMIT,
        confidence: typing.Optional[float] = OMIT,
        kind: typing.Optional[str] = OMIT,
        notability: typing.Optional[str] = OMIT,
        provenance: typing.Optional[str] = OMIT,
        weight: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainClaimResponse:
        """
        Parameters
        ----------
        claim_id : str


        claim : str

        audience_scope : typing.Optional[str]

        confidence : typing.Optional[float]

        kind : typing.Optional[str]

        notability : typing.Optional[str]

        provenance : typing.Optional[str]

        weight : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimResponse
            Claim

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_supersede_claim(
            claim_id="claim_id",
            claim="claim",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_supersede_claim(
            claim_id,
            claim=claim,
            audience_scope=audience_scope,
            confidence=confidence,
            kind=kind,
            notability=notability,
            provenance=provenance,
            weight=weight,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_brain_controller_dream(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainDreamResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainDreamResponse
            Result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_dream()
        """
        _response = self._raw_client.ankole_web_brain_controller_dream(request_options=request_options)
        return _response.data

    def ankole_web_brain_controller_decide_suggestion(
        self,
        suggestion_id: str,
        *,
        decision: BrainSuggestionDecideRequestDecision,
        extractable: typing.Optional[bool] = OMIT,
        primitive: typing.Optional[str] = OMIT,
        slug_prefix: typing.Optional[str] = OMIT,
        target_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainPromotionResultResponse:
        """
        Parameters
        ----------
        suggestion_id : str


        decision : BrainSuggestionDecideRequestDecision

        extractable : typing.Optional[bool]

        primitive : typing.Optional[str]

        slug_prefix : typing.Optional[str]

        target_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainPromotionResultResponse
            Result

        Examples
        --------
        from fern.brain import BrainSuggestionDecideRequestDecision

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_decide_suggestion(
            suggestion_id="suggestion_id",
            decision=BrainSuggestionDecideRequestDecision.APPROVE,
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_decide_suggestion(
            suggestion_id,
            decision=decision,
            extractable=extractable,
            primitive=primitive,
            slug_prefix=slug_prefix,
            target_type=target_type,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_brain_controller_principal_knowledge(
        self, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainClaimListResponse:
        """
        Parameters
        ----------
        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimListResponse
            Claims

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_principal_knowledge(
            principal_uid="principal_uid",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_principal_knowledge(
            principal_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_list_claims(
        self,
        *,
        object_slug: typing.Optional[str] = None,
        claim_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainClaimListResponse:
        """
        Parameters
        ----------
        object_slug : typing.Optional[str]


        claim_type : typing.Optional[str]


        status : typing.Optional[str]


        q : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimListResponse
            Claims

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_list_claims()
        """
        _response = self._raw_client.ankole_web_brain_controller_list_claims(
            object_slug=object_slug, claim_type=claim_type, status=status, q=q, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_decide_contradiction(
        self,
        contradiction_id: str,
        *,
        status: BrainContradictionDecideRequestStatus,
        resolution_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainContradictionDecisionResponse:
        """
        Parameters
        ----------
        contradiction_id : str


        status : BrainContradictionDecideRequestStatus

        resolution_note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainContradictionDecisionResponse
            Decision

        Examples
        --------
        from fern.brain import BrainContradictionDecideRequestStatus

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_decide_contradiction(
            contradiction_id="contradiction_id",
            status=BrainContradictionDecideRequestStatus.RESOLVED,
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_decide_contradiction(
            contradiction_id, status=status, resolution_note=resolution_note, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_list_objects(
        self,
        *,
        prefix: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainObjectListResponse:
        """
        Parameters
        ----------
        prefix : typing.Optional[str]


        q : typing.Optional[str]


        deleted : typing.Optional[bool]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectListResponse
            Objects

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_list_objects()
        """
        _response = self._raw_client.ankole_web_brain_controller_list_objects(
            prefix=prefix, q=q, deleted=deleted, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_create_object(
        self,
        *,
        body: str,
        meta: typing.Dict[str, typing.Any],
        slug: str,
        title: str,
        type: str,
        effective_date: typing.Optional[dt.date] = OMIT,
        subtype: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainObjectShowResponse:
        """
        Parameters
        ----------
        body : str

        meta : typing.Dict[str, typing.Any]

        slug : str

        title : str

        type : str

        effective_date : typing.Optional[dt.date]

        subtype : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectShowResponse
            Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_create_object(
            body="body",
            meta={"key": "value"},
            slug="slug",
            title="title",
            type="type",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_create_object(
            body=body,
            meta=meta,
            slug=slug,
            title=title,
            type=type,
            effective_date=effective_date,
            subtype=subtype,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_brain_controller_update_object(
        self,
        *,
        body: str,
        expected_content_hash: str,
        meta: typing.Dict[str, typing.Any],
        slug: str,
        title: str,
        effective_date: typing.Optional[dt.date] = OMIT,
        subtype: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainObjectShowResponse:
        """
        Parameters
        ----------
        body : str

        expected_content_hash : str

        meta : typing.Dict[str, typing.Any]

        slug : str

        title : str

        effective_date : typing.Optional[dt.date]

        subtype : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectShowResponse
            Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_update_object(
            body="body",
            expected_content_hash="expected_content_hash",
            meta={"key": "value"},
            slug="slug",
            title="title",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_update_object(
            body=body,
            expected_content_hash=expected_content_hash,
            meta=meta,
            slug=slug,
            title=title,
            effective_date=effective_date,
            subtype=subtype,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_brain_controller_list_contradictions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainContradictionListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainContradictionListResponse
            Contradictions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_list_contradictions()
        """
        _response = self._raw_client.ankole_web_brain_controller_list_contradictions(
            status=status, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_object_versions(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectVersionsResponse:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectVersionsResponse
            Versions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_object_versions(
            slug="slug",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_object_versions(
            slug=slug, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_rollback_object(
        self, *, slug: str, version_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        slug : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_rollback_object(
            slug="slug",
            version_id="version_id",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_rollback_object(
            slug=slug, version_id=version_id, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_archive_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSourceArchiveResponse:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceArchiveResponse
            Source

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_archive_source(
            source_id="source_id",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_archive_source(
            source_id, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_object_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectTypesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectTypesResponse
            Types

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_object_types()
        """
        _response = self._raw_client.ankole_web_brain_controller_object_types(request_options=request_options)
        return _response.data

    def ankole_web_brain_controller_show_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectShowResponse:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectShowResponse
            Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_show_object(
            slug="slug",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_show_object(slug=slug, request_options=request_options)
        return _response.data

    def ankole_web_brain_controller_learn_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSourceLearnResponse:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceLearnResponse
            Result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_learn_source(
            source_id="source_id",
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_learn_source(
            source_id, request_options=request_options
        )
        return _response.data

    def ankole_web_brain_controller_decide_merge_suggestion(
        self,
        suggestion_id: str,
        *,
        decision: BrainMergeSuggestionDecideRequestDecision,
        canonical_slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainMergeResultResponse:
        """
        Parameters
        ----------
        suggestion_id : str


        decision : BrainMergeSuggestionDecideRequestDecision

        canonical_slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainMergeResultResponse
            Result

        Examples
        --------
        from fern.brain import BrainMergeSuggestionDecideRequestDecision

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.brain.ankole_web_brain_controller_decide_merge_suggestion(
            suggestion_id="suggestion_id",
            decision=BrainMergeSuggestionDecideRequestDecision.APPROVE,
        )
        """
        _response = self._raw_client.ankole_web_brain_controller_decide_merge_suggestion(
            suggestion_id, decision=decision, canonical_slug=canonical_slug, request_options=request_options
        )
        return _response.data


class AsyncBrainClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBrainClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBrainClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBrainClient
        """
        return self._raw_client

    async def ankole_web_brain_controller_list_merge_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainMergeSuggestionListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainMergeSuggestionListResponse
            Merge suggestions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_list_merge_suggestions()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_list_merge_suggestions(
            status=status, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_resolve_take(
        self,
        claim_id: str,
        *,
        resolved_quality: BrainTakeResolveRequestResolvedQuality,
        resolution_provenance: typing.Optional[str] = OMIT,
        resolved_outcome: typing.Optional[bool] = OMIT,
        resolved_unit: typing.Optional[str] = OMIT,
        resolved_value: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainClaimResponse:
        """
        Parameters
        ----------
        claim_id : str


        resolved_quality : BrainTakeResolveRequestResolvedQuality

        resolution_provenance : typing.Optional[str]

        resolved_outcome : typing.Optional[bool]

        resolved_unit : typing.Optional[str]

        resolved_value : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimResponse
            Claim

        Examples
        --------
        import asyncio

        from fern.brain import BrainTakeResolveRequestResolvedQuality

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_resolve_take(
                claim_id="claim_id",
                resolved_quality=BrainTakeResolveRequestResolvedQuality.CORRECT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_resolve_take(
            claim_id,
            resolved_quality=resolved_quality,
            resolution_provenance=resolution_provenance,
            resolved_outcome=resolved_outcome,
            resolved_unit=resolved_unit,
            resolved_value=resolved_value,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_brain_controller_forget_claim(
        self, claim_id: str, *, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainClaimResponse:
        """
        Parameters
        ----------
        claim_id : str


        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimResponse
            Claim

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_forget_claim(
                claim_id="claim_id",
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_forget_claim(
            claim_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_list_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSuggestionListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSuggestionListResponse
            Suggestions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_list_suggestions()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_list_suggestions(
            status=status, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_fork_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_fork_object(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_fork_object(
            slug=slug, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_forget_object(
        self, *, reason: str, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        reason : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_forget_object(
                reason="reason",
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_forget_object(
            reason=reason, slug=slug, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_search_preview(
        self,
        *,
        principal_uid: str,
        query: str,
        asker_uid: typing.Optional[str] = OMIT,
        disclosure_mode: typing.Optional[BrainSearchPreviewRequestDisclosureMode] = OMIT,
        present_uids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainSearchPreviewResponse:
        """
        Parameters
        ----------
        principal_uid : str

        query : str

        asker_uid : typing.Optional[str]

        disclosure_mode : typing.Optional[BrainSearchPreviewRequestDisclosureMode]

        present_uids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSearchPreviewResponse
            Result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_search_preview(
                principal_uid="principal_uid",
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_search_preview(
            principal_uid=principal_uid,
            query=query,
            asker_uid=asker_uid,
            disclosure_mode=disclosure_mode,
            present_uids=present_uids,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_brain_controller_update_source(
        self,
        source_id: str,
        *,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainSourceCreateResponse:
        """
        Parameters
        ----------
        source_id : str


        default_audience_scope : typing.Optional[str]
            Applies when a conversation first enters Brain. Null keeps it private to the submitting Human. Existing conversations keep their audience.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceCreateResponse
            Source

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_update_source(
                source_id="source_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_update_source(
            source_id, default_audience_scope=default_audience_scope, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_list_sources(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSourceListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceListResponse
            Sources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_list_sources()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_list_sources(request_options=request_options)
        return _response.data

    async def ankole_web_brain_controller_create_source(
        self,
        *,
        kind: BrainSourceCreateRequestKind,
        name: str,
        upstream_id: str,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainSourceCreateResponse:
        """
        Parameters
        ----------
        kind : BrainSourceCreateRequestKind

        name : str

        upstream_id : str

        config : typing.Optional[typing.Dict[str, typing.Any]]

        default_audience_scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceCreateResponse
            Source

        Examples
        --------
        import asyncio

        from fern.brain import BrainSourceCreateRequestKind

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_create_source(
                kind=BrainSourceCreateRequestKind.FILE,
                name="name",
                upstream_id="upstream_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_create_source(
            kind=kind,
            name=name,
            upstream_id=upstream_id,
            config=config,
            default_audience_scope=default_audience_scope,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_brain_controller_restore_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_restore_object(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_restore_object(
            slug=slug, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainHealthResponse
            Health

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_health(request_options=request_options)
        return _response.data

    async def ankole_web_brain_controller_supersede_claim(
        self,
        claim_id: str,
        *,
        claim: str,
        audience_scope: typing.Optional[str] = OMIT,
        confidence: typing.Optional[float] = OMIT,
        kind: typing.Optional[str] = OMIT,
        notability: typing.Optional[str] = OMIT,
        provenance: typing.Optional[str] = OMIT,
        weight: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainClaimResponse:
        """
        Parameters
        ----------
        claim_id : str


        claim : str

        audience_scope : typing.Optional[str]

        confidence : typing.Optional[float]

        kind : typing.Optional[str]

        notability : typing.Optional[str]

        provenance : typing.Optional[str]

        weight : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimResponse
            Claim

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_supersede_claim(
                claim_id="claim_id",
                claim="claim",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_supersede_claim(
            claim_id,
            claim=claim,
            audience_scope=audience_scope,
            confidence=confidence,
            kind=kind,
            notability=notability,
            provenance=provenance,
            weight=weight,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_brain_controller_dream(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainDreamResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainDreamResponse
            Result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_dream()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_dream(request_options=request_options)
        return _response.data

    async def ankole_web_brain_controller_decide_suggestion(
        self,
        suggestion_id: str,
        *,
        decision: BrainSuggestionDecideRequestDecision,
        extractable: typing.Optional[bool] = OMIT,
        primitive: typing.Optional[str] = OMIT,
        slug_prefix: typing.Optional[str] = OMIT,
        target_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainPromotionResultResponse:
        """
        Parameters
        ----------
        suggestion_id : str


        decision : BrainSuggestionDecideRequestDecision

        extractable : typing.Optional[bool]

        primitive : typing.Optional[str]

        slug_prefix : typing.Optional[str]

        target_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainPromotionResultResponse
            Result

        Examples
        --------
        import asyncio

        from fern.brain import BrainSuggestionDecideRequestDecision

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_decide_suggestion(
                suggestion_id="suggestion_id",
                decision=BrainSuggestionDecideRequestDecision.APPROVE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_decide_suggestion(
            suggestion_id,
            decision=decision,
            extractable=extractable,
            primitive=primitive,
            slug_prefix=slug_prefix,
            target_type=target_type,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_brain_controller_principal_knowledge(
        self, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainClaimListResponse:
        """
        Parameters
        ----------
        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimListResponse
            Claims

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_principal_knowledge(
                principal_uid="principal_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_principal_knowledge(
            principal_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_list_claims(
        self,
        *,
        object_slug: typing.Optional[str] = None,
        claim_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainClaimListResponse:
        """
        Parameters
        ----------
        object_slug : typing.Optional[str]


        claim_type : typing.Optional[str]


        status : typing.Optional[str]


        q : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainClaimListResponse
            Claims

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_list_claims()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_list_claims(
            object_slug=object_slug, claim_type=claim_type, status=status, q=q, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_decide_contradiction(
        self,
        contradiction_id: str,
        *,
        status: BrainContradictionDecideRequestStatus,
        resolution_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainContradictionDecisionResponse:
        """
        Parameters
        ----------
        contradiction_id : str


        status : BrainContradictionDecideRequestStatus

        resolution_note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainContradictionDecisionResponse
            Decision

        Examples
        --------
        import asyncio

        from fern.brain import BrainContradictionDecideRequestStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_decide_contradiction(
                contradiction_id="contradiction_id",
                status=BrainContradictionDecideRequestStatus.RESOLVED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_decide_contradiction(
            contradiction_id, status=status, resolution_note=resolution_note, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_list_objects(
        self,
        *,
        prefix: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainObjectListResponse:
        """
        Parameters
        ----------
        prefix : typing.Optional[str]


        q : typing.Optional[str]


        deleted : typing.Optional[bool]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectListResponse
            Objects

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_list_objects()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_list_objects(
            prefix=prefix, q=q, deleted=deleted, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_create_object(
        self,
        *,
        body: str,
        meta: typing.Dict[str, typing.Any],
        slug: str,
        title: str,
        type: str,
        effective_date: typing.Optional[dt.date] = OMIT,
        subtype: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainObjectShowResponse:
        """
        Parameters
        ----------
        body : str

        meta : typing.Dict[str, typing.Any]

        slug : str

        title : str

        type : str

        effective_date : typing.Optional[dt.date]

        subtype : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectShowResponse
            Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_create_object(
                body="body",
                meta={"key": "value"},
                slug="slug",
                title="title",
                type="type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_create_object(
            body=body,
            meta=meta,
            slug=slug,
            title=title,
            type=type,
            effective_date=effective_date,
            subtype=subtype,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_brain_controller_update_object(
        self,
        *,
        body: str,
        expected_content_hash: str,
        meta: typing.Dict[str, typing.Any],
        slug: str,
        title: str,
        effective_date: typing.Optional[dt.date] = OMIT,
        subtype: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainObjectShowResponse:
        """
        Parameters
        ----------
        body : str

        expected_content_hash : str

        meta : typing.Dict[str, typing.Any]

        slug : str

        title : str

        effective_date : typing.Optional[dt.date]

        subtype : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectShowResponse
            Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_update_object(
                body="body",
                expected_content_hash="expected_content_hash",
                meta={"key": "value"},
                slug="slug",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_update_object(
            body=body,
            expected_content_hash=expected_content_hash,
            meta=meta,
            slug=slug,
            title=title,
            effective_date=effective_date,
            subtype=subtype,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_brain_controller_list_contradictions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainContradictionListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainContradictionListResponse
            Contradictions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_list_contradictions()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_list_contradictions(
            status=status, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_object_versions(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectVersionsResponse:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectVersionsResponse
            Versions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_object_versions(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_object_versions(
            slug=slug, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_rollback_object(
        self, *, slug: str, version_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectSummaryResponse:
        """
        Parameters
        ----------
        slug : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectSummaryResponse
            Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_rollback_object(
                slug="slug",
                version_id="version_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_rollback_object(
            slug=slug, version_id=version_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_archive_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSourceArchiveResponse:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceArchiveResponse
            Source

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_archive_source(
                source_id="source_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_archive_source(
            source_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_object_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectTypesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectTypesResponse
            Types

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_object_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_object_types(request_options=request_options)
        return _response.data

    async def ankole_web_brain_controller_show_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainObjectShowResponse:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainObjectShowResponse
            Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_show_object(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_show_object(
            slug=slug, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_learn_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BrainSourceLearnResponse:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainSourceLearnResponse
            Result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_learn_source(
                source_id="source_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_learn_source(
            source_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_brain_controller_decide_merge_suggestion(
        self,
        suggestion_id: str,
        *,
        decision: BrainMergeSuggestionDecideRequestDecision,
        canonical_slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BrainMergeResultResponse:
        """
        Parameters
        ----------
        suggestion_id : str


        decision : BrainMergeSuggestionDecideRequestDecision

        canonical_slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BrainMergeResultResponse
            Result

        Examples
        --------
        import asyncio

        from fern.brain import BrainMergeSuggestionDecideRequestDecision

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.brain.ankole_web_brain_controller_decide_merge_suggestion(
                suggestion_id="suggestion_id",
                decision=BrainMergeSuggestionDecideRequestDecision.APPROVE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_brain_controller_decide_merge_suggestion(
            suggestion_id, decision=decision, canonical_slug=canonical_slug, request_options=request_options
        )
        return _response.data
