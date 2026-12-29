

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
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
from .types.brain_contradiction_decide_request_status import BrainContradictionDecideRequestStatus
from .types.brain_merge_suggestion_decide_request_decision import BrainMergeSuggestionDecideRequestDecision
from .types.brain_search_preview_request_disclosure_mode import BrainSearchPreviewRequestDisclosureMode
from .types.brain_source_create_request_kind import BrainSourceCreateRequestKind
from .types.brain_suggestion_decide_request_decision import BrainSuggestionDecideRequestDecision
from .types.brain_take_resolve_request_resolved_quality import BrainTakeResolveRequestResolvedQuality
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBrainClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def ankole_web_brain_controller_list_merge_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainMergeSuggestionListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainMergeSuggestionListResponse]
            Merge suggestions
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/merge-suggestions",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainMergeSuggestionListResponse,
                    parse_obj_as(
                        type_=BrainMergeSuggestionListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[BrainClaimResponse]:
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
        HttpResponse[BrainClaimResponse]
            Claim
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/claims/{encode_path_param(claim_id)}/resolve",
            method="POST",
            json={
                "resolution_provenance": resolution_provenance,
                "resolved_outcome": resolved_outcome,
                "resolved_quality": resolved_quality,
                "resolved_unit": resolved_unit,
                "resolved_value": resolved_value,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimResponse,
                    parse_obj_as(
                        type_=BrainClaimResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_forget_claim(
        self, claim_id: str, *, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainClaimResponse]:
        """
        Parameters
        ----------
        claim_id : str


        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainClaimResponse]
            Claim
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/claims/{encode_path_param(claim_id)}/forget",
            method="POST",
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimResponse,
                    parse_obj_as(
                        type_=BrainClaimResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_list_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainSuggestionListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainSuggestionListResponse]
            Suggestions
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/suggestions",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSuggestionListResponse,
                    parse_obj_as(
                        type_=BrainSuggestionListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_fork_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/fork",
            method="POST",
            json={
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_forget_object(
        self, *, reason: str, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        reason : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/forget",
            method="POST",
            json={
                "reason": reason,
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_search_preview(
        self,
        *,
        principal_uid: str,
        query: str,
        asker_uid: typing.Optional[str] = OMIT,
        disclosure_mode: typing.Optional[BrainSearchPreviewRequestDisclosureMode] = OMIT,
        present_uids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BrainSearchPreviewResponse]:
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
        HttpResponse[BrainSearchPreviewResponse]
            Result
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/search-preview",
            method="POST",
            json={
                "asker_uid": asker_uid,
                "disclosure_mode": disclosure_mode,
                "present_uids": present_uids,
                "principal_uid": principal_uid,
                "query": query,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSearchPreviewResponse,
                    parse_obj_as(
                        type_=BrainSearchPreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_update_source(
        self,
        source_id: str,
        *,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BrainSourceCreateResponse]:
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
        HttpResponse[BrainSourceCreateResponse]
            Source
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/sources/{encode_path_param(source_id)}",
            method="PATCH",
            json={
                "default_audience_scope": default_audience_scope,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceCreateResponse,
                    parse_obj_as(
                        type_=BrainSourceCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_list_sources(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainSourceListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainSourceListResponse]
            Sources
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/sources",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceListResponse,
                    parse_obj_as(
                        type_=BrainSourceListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_create_source(
        self,
        *,
        kind: BrainSourceCreateRequestKind,
        name: str,
        upstream_id: str,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BrainSourceCreateResponse]:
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
        HttpResponse[BrainSourceCreateResponse]
            Source
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/sources",
            method="POST",
            json={
                "config": config,
                "default_audience_scope": default_audience_scope,
                "kind": kind,
                "name": name,
                "upstream_id": upstream_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceCreateResponse,
                    parse_obj_as(
                        type_=BrainSourceCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_restore_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/restore",
            method="POST",
            json={
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainHealthResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainHealthResponse]
            Health
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainHealthResponse,
                    parse_obj_as(
                        type_=BrainHealthResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[BrainClaimResponse]:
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
        HttpResponse[BrainClaimResponse]
            Claim
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/claims/{encode_path_param(claim_id)}/supersede",
            method="POST",
            json={
                "audience_scope": audience_scope,
                "claim": claim,
                "confidence": confidence,
                "kind": kind,
                "notability": notability,
                "provenance": provenance,
                "weight": weight,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimResponse,
                    parse_obj_as(
                        type_=BrainClaimResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_dream(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainDreamResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainDreamResponse]
            Result
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/dream",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainDreamResponse,
                    parse_obj_as(
                        type_=BrainDreamResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[BrainPromotionResultResponse]:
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
        HttpResponse[BrainPromotionResultResponse]
            Result
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/suggestions/{encode_path_param(suggestion_id)}/decide",
            method="POST",
            json={
                "decision": decision,
                "extractable": extractable,
                "primitive": primitive,
                "slug_prefix": slug_prefix,
                "target_type": target_type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainPromotionResultResponse,
                    parse_obj_as(
                        type_=BrainPromotionResultResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_principal_knowledge(
        self, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainClaimListResponse]:
        """
        Parameters
        ----------
        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainClaimListResponse]
            Claims
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/principals/{encode_path_param(principal_uid)}/knowledge",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimListResponse,
                    parse_obj_as(
                        type_=BrainClaimListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_list_claims(
        self,
        *,
        object_slug: typing.Optional[str] = None,
        claim_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BrainClaimListResponse]:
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
        HttpResponse[BrainClaimListResponse]
            Claims
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/claims",
            method="GET",
            params={
                "object_slug": object_slug,
                "claim_type": claim_type,
                "status": status,
                "q": q,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimListResponse,
                    parse_obj_as(
                        type_=BrainClaimListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_decide_contradiction(
        self,
        contradiction_id: str,
        *,
        status: BrainContradictionDecideRequestStatus,
        resolution_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BrainContradictionDecisionResponse]:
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
        HttpResponse[BrainContradictionDecisionResponse]
            Decision
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/contradictions/{encode_path_param(contradiction_id)}/decide",
            method="POST",
            json={
                "resolution_note": resolution_note,
                "status": status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainContradictionDecisionResponse,
                    parse_obj_as(
                        type_=BrainContradictionDecisionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_list_objects(
        self,
        *,
        prefix: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BrainObjectListResponse]:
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
        HttpResponse[BrainObjectListResponse]
            Objects
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects",
            method="GET",
            params={
                "prefix": prefix,
                "q": q,
                "deleted": deleted,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectListResponse,
                    parse_obj_as(
                        type_=BrainObjectListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[BrainObjectShowResponse]:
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
        HttpResponse[BrainObjectShowResponse]
            Object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects",
            method="POST",
            json={
                "body": body,
                "effective_date": effective_date,
                "meta": meta,
                "slug": slug,
                "subtype": subtype,
                "title": title,
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectShowResponse,
                    parse_obj_as(
                        type_=BrainObjectShowResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[BrainObjectShowResponse]:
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
        HttpResponse[BrainObjectShowResponse]
            Object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects",
            method="PUT",
            json={
                "body": body,
                "effective_date": effective_date,
                "expected_content_hash": expected_content_hash,
                "meta": meta,
                "slug": slug,
                "subtype": subtype,
                "title": title,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectShowResponse,
                    parse_obj_as(
                        type_=BrainObjectShowResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_list_contradictions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainContradictionListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainContradictionListResponse]
            Contradictions
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/contradictions",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainContradictionListResponse,
                    parse_obj_as(
                        type_=BrainContradictionListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_object_versions(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainObjectVersionsResponse]:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainObjectVersionsResponse]
            Versions
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/versions",
            method="GET",
            params={
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectVersionsResponse,
                    parse_obj_as(
                        type_=BrainObjectVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_rollback_object(
        self, *, slug: str, version_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        slug : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/rollback",
            method="POST",
            json={
                "slug": slug,
                "version_id": version_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_archive_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainSourceArchiveResponse]:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainSourceArchiveResponse]
            Source
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/sources/{encode_path_param(source_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceArchiveResponse,
                    parse_obj_as(
                        type_=BrainSourceArchiveResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_object_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainObjectTypesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainObjectTypesResponse]
            Types
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/object-types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectTypesResponse,
                    parse_obj_as(
                        type_=BrainObjectTypesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_show_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainObjectShowResponse]:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainObjectShowResponse]
            Object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/show",
            method="GET",
            params={
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectShowResponse,
                    parse_obj_as(
                        type_=BrainObjectShowResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_learn_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BrainSourceLearnResponse]:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BrainSourceLearnResponse]
            Result
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/sources/{encode_path_param(source_id)}/learn",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceLearnResponse,
                    parse_obj_as(
                        type_=BrainSourceLearnResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_brain_controller_decide_merge_suggestion(
        self,
        suggestion_id: str,
        *,
        decision: BrainMergeSuggestionDecideRequestDecision,
        canonical_slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BrainMergeResultResponse]:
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
        HttpResponse[BrainMergeResultResponse]
            Result
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/brain/merge-suggestions/{encode_path_param(suggestion_id)}/decide",
            method="POST",
            json={
                "canonical_slug": canonical_slug,
                "decision": decision,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainMergeResultResponse,
                    parse_obj_as(
                        type_=BrainMergeResultResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawBrainClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def ankole_web_brain_controller_list_merge_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainMergeSuggestionListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainMergeSuggestionListResponse]
            Merge suggestions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/merge-suggestions",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainMergeSuggestionListResponse,
                    parse_obj_as(
                        type_=BrainMergeSuggestionListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[BrainClaimResponse]:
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
        AsyncHttpResponse[BrainClaimResponse]
            Claim
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/claims/{encode_path_param(claim_id)}/resolve",
            method="POST",
            json={
                "resolution_provenance": resolution_provenance,
                "resolved_outcome": resolved_outcome,
                "resolved_quality": resolved_quality,
                "resolved_unit": resolved_unit,
                "resolved_value": resolved_value,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimResponse,
                    parse_obj_as(
                        type_=BrainClaimResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_forget_claim(
        self, claim_id: str, *, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainClaimResponse]:
        """
        Parameters
        ----------
        claim_id : str


        reason : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainClaimResponse]
            Claim
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/claims/{encode_path_param(claim_id)}/forget",
            method="POST",
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimResponse,
                    parse_obj_as(
                        type_=BrainClaimResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_list_suggestions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainSuggestionListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainSuggestionListResponse]
            Suggestions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/suggestions",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSuggestionListResponse,
                    parse_obj_as(
                        type_=BrainSuggestionListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_fork_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/fork",
            method="POST",
            json={
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_forget_object(
        self, *, reason: str, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        reason : str

        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/forget",
            method="POST",
            json={
                "reason": reason,
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_search_preview(
        self,
        *,
        principal_uid: str,
        query: str,
        asker_uid: typing.Optional[str] = OMIT,
        disclosure_mode: typing.Optional[BrainSearchPreviewRequestDisclosureMode] = OMIT,
        present_uids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BrainSearchPreviewResponse]:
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
        AsyncHttpResponse[BrainSearchPreviewResponse]
            Result
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/search-preview",
            method="POST",
            json={
                "asker_uid": asker_uid,
                "disclosure_mode": disclosure_mode,
                "present_uids": present_uids,
                "principal_uid": principal_uid,
                "query": query,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSearchPreviewResponse,
                    parse_obj_as(
                        type_=BrainSearchPreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_update_source(
        self,
        source_id: str,
        *,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BrainSourceCreateResponse]:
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
        AsyncHttpResponse[BrainSourceCreateResponse]
            Source
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/sources/{encode_path_param(source_id)}",
            method="PATCH",
            json={
                "default_audience_scope": default_audience_scope,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceCreateResponse,
                    parse_obj_as(
                        type_=BrainSourceCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_list_sources(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainSourceListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainSourceListResponse]
            Sources
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/sources",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceListResponse,
                    parse_obj_as(
                        type_=BrainSourceListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_create_source(
        self,
        *,
        kind: BrainSourceCreateRequestKind,
        name: str,
        upstream_id: str,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        default_audience_scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BrainSourceCreateResponse]:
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
        AsyncHttpResponse[BrainSourceCreateResponse]
            Source
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/sources",
            method="POST",
            json={
                "config": config,
                "default_audience_scope": default_audience_scope,
                "kind": kind,
                "name": name,
                "upstream_id": upstream_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceCreateResponse,
                    parse_obj_as(
                        type_=BrainSourceCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_restore_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/restore",
            method="POST",
            json={
                "slug": slug,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainHealthResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainHealthResponse]
            Health
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainHealthResponse,
                    parse_obj_as(
                        type_=BrainHealthResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[BrainClaimResponse]:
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
        AsyncHttpResponse[BrainClaimResponse]
            Claim
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/claims/{encode_path_param(claim_id)}/supersede",
            method="POST",
            json={
                "audience_scope": audience_scope,
                "claim": claim,
                "confidence": confidence,
                "kind": kind,
                "notability": notability,
                "provenance": provenance,
                "weight": weight,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimResponse,
                    parse_obj_as(
                        type_=BrainClaimResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_dream(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainDreamResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainDreamResponse]
            Result
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/dream",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainDreamResponse,
                    parse_obj_as(
                        type_=BrainDreamResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[BrainPromotionResultResponse]:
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
        AsyncHttpResponse[BrainPromotionResultResponse]
            Result
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/suggestions/{encode_path_param(suggestion_id)}/decide",
            method="POST",
            json={
                "decision": decision,
                "extractable": extractable,
                "primitive": primitive,
                "slug_prefix": slug_prefix,
                "target_type": target_type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainPromotionResultResponse,
                    parse_obj_as(
                        type_=BrainPromotionResultResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_principal_knowledge(
        self, principal_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainClaimListResponse]:
        """
        Parameters
        ----------
        principal_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainClaimListResponse]
            Claims
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/principals/{encode_path_param(principal_uid)}/knowledge",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimListResponse,
                    parse_obj_as(
                        type_=BrainClaimListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_list_claims(
        self,
        *,
        object_slug: typing.Optional[str] = None,
        claim_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BrainClaimListResponse]:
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
        AsyncHttpResponse[BrainClaimListResponse]
            Claims
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/claims",
            method="GET",
            params={
                "object_slug": object_slug,
                "claim_type": claim_type,
                "status": status,
                "q": q,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainClaimListResponse,
                    parse_obj_as(
                        type_=BrainClaimListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_decide_contradiction(
        self,
        contradiction_id: str,
        *,
        status: BrainContradictionDecideRequestStatus,
        resolution_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BrainContradictionDecisionResponse]:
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
        AsyncHttpResponse[BrainContradictionDecisionResponse]
            Decision
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/contradictions/{encode_path_param(contradiction_id)}/decide",
            method="POST",
            json={
                "resolution_note": resolution_note,
                "status": status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainContradictionDecisionResponse,
                    parse_obj_as(
                        type_=BrainContradictionDecisionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_list_objects(
        self,
        *,
        prefix: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BrainObjectListResponse]:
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
        AsyncHttpResponse[BrainObjectListResponse]
            Objects
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects",
            method="GET",
            params={
                "prefix": prefix,
                "q": q,
                "deleted": deleted,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectListResponse,
                    parse_obj_as(
                        type_=BrainObjectListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[BrainObjectShowResponse]:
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
        AsyncHttpResponse[BrainObjectShowResponse]
            Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects",
            method="POST",
            json={
                "body": body,
                "effective_date": effective_date,
                "meta": meta,
                "slug": slug,
                "subtype": subtype,
                "title": title,
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectShowResponse,
                    parse_obj_as(
                        type_=BrainObjectShowResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[BrainObjectShowResponse]:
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
        AsyncHttpResponse[BrainObjectShowResponse]
            Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects",
            method="PUT",
            json={
                "body": body,
                "effective_date": effective_date,
                "expected_content_hash": expected_content_hash,
                "meta": meta,
                "slug": slug,
                "subtype": subtype,
                "title": title,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectShowResponse,
                    parse_obj_as(
                        type_=BrainObjectShowResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_list_contradictions(
        self, *, status: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainContradictionListResponse]:
        """
        Parameters
        ----------
        status : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainContradictionListResponse]
            Contradictions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/contradictions",
            method="GET",
            params={
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainContradictionListResponse,
                    parse_obj_as(
                        type_=BrainContradictionListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_object_versions(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainObjectVersionsResponse]:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainObjectVersionsResponse]
            Versions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/versions",
            method="GET",
            params={
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectVersionsResponse,
                    parse_obj_as(
                        type_=BrainObjectVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_rollback_object(
        self, *, slug: str, version_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainObjectSummaryResponse]:
        """
        Parameters
        ----------
        slug : str

        version_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainObjectSummaryResponse]
            Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/rollback",
            method="POST",
            json={
                "slug": slug,
                "version_id": version_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectSummaryResponse,
                    parse_obj_as(
                        type_=BrainObjectSummaryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_archive_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainSourceArchiveResponse]:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainSourceArchiveResponse]
            Source
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/sources/{encode_path_param(source_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceArchiveResponse,
                    parse_obj_as(
                        type_=BrainSourceArchiveResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_object_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainObjectTypesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainObjectTypesResponse]
            Types
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/object-types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectTypesResponse,
                    parse_obj_as(
                        type_=BrainObjectTypesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_show_object(
        self, *, slug: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainObjectShowResponse]:
        """
        Parameters
        ----------
        slug : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainObjectShowResponse]
            Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/brain/objects/show",
            method="GET",
            params={
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainObjectShowResponse,
                    parse_obj_as(
                        type_=BrainObjectShowResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_learn_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BrainSourceLearnResponse]:
        """
        Parameters
        ----------
        source_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BrainSourceLearnResponse]
            Result
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/sources/{encode_path_param(source_id)}/learn",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainSourceLearnResponse,
                    parse_obj_as(
                        type_=BrainSourceLearnResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_brain_controller_decide_merge_suggestion(
        self,
        suggestion_id: str,
        *,
        decision: BrainMergeSuggestionDecideRequestDecision,
        canonical_slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BrainMergeResultResponse]:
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
        AsyncHttpResponse[BrainMergeResultResponse]
            Result
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/brain/merge-suggestions/{encode_path_param(suggestion_id)}/decide",
            method="POST",
            json={
                "canonical_slug": canonical_slug,
                "decision": decision,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BrainMergeResultResponse,
                    parse_obj_as(
                        type_=BrainMergeResultResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
