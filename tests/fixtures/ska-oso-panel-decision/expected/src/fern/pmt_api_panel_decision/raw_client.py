

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.http_validation_error import HttpValidationError
from ..types.metadata import Metadata
from ..types.panel_decision import PanelDecision
from ..types.panel_review_status import PanelReviewStatus
from ..types.recommendation import Recommendation
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPmtApiPanelDecisionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_panel_decision(
        self,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Create a new panel decision for proposals in a panel.

        Persists the panel decision in the underlying data store.

        Returns:
            str: The identifier (id) of the created panel decision.

        Parameters
        ----------
        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ska-oso-services/oso/api/v5/pht/panel/decision/create",
            method="POST",
            json={
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=Metadata, direction="write"
                ),
                "cycle": cycle,
                "decision_id": decision_id,
                "panel_id": panel_id,
                "prsl_id": prsl_id,
                "score": score,
                "rank": rank,
                "recommendation": recommendation,
                "status": status,
                "excluded_from_decision": excluded_from_decision,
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
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_panel_decision(
        self, decision_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PanelDecision]:
        """
        Retrieves a decision for a panel from the ODA based on the decision_id.

        Returns:
            PanelDecision: The created panel decision, validated against the schema.
            This includes the metadata such as `created_by`, and `created_on`.

        Parameters
        ----------
        decision_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PanelDecision]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"ska-oso-services/oso/api/v5/pht/panel/decision/{encode_path_param(decision_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PanelDecision,
                    parse_obj_as(
                        type_=PanelDecision,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_panel_decision(
        self,
        decision_id_: str,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PanelDecision]:
        """
        Updates a decision in the ODA.

        Parameters
        ----------
        decision_id_ : str

        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PanelDecision]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"ska-oso-services/oso/api/v5/pht/panel/decision/{encode_path_param(decision_id_)}",
            method="PUT",
            json={
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=Metadata, direction="write"
                ),
                "cycle": cycle,
                "decision_id": decision_id,
                "panel_id": panel_id,
                "prsl_id": prsl_id,
                "score": score,
                "rank": rank,
                "recommendation": recommendation,
                "status": status,
                "excluded_from_decision": excluded_from_decision,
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
                    PanelDecision,
                    parse_obj_as(
                        type_=PanelDecision,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_panel_decisions_for_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[PanelDecision]]:
        """
        Retrieves the latest panel Decision for all proposals from the
        ODA, if available

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PanelDecision]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "ska-oso-services/oso/api/v5/pht/panel/decision/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PanelDecision],
                    parse_obj_as(
                        type_=typing.List[PanelDecision],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawPmtApiPanelDecisionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_panel_decision(
        self,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Create a new panel decision for proposals in a panel.

        Persists the panel decision in the underlying data store.

        Returns:
            str: The identifier (id) of the created panel decision.

        Parameters
        ----------
        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ska-oso-services/oso/api/v5/pht/panel/decision/create",
            method="POST",
            json={
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=Metadata, direction="write"
                ),
                "cycle": cycle,
                "decision_id": decision_id,
                "panel_id": panel_id,
                "prsl_id": prsl_id,
                "score": score,
                "rank": rank,
                "recommendation": recommendation,
                "status": status,
                "excluded_from_decision": excluded_from_decision,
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
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_panel_decision(
        self, decision_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PanelDecision]:
        """
        Retrieves a decision for a panel from the ODA based on the decision_id.

        Returns:
            PanelDecision: The created panel decision, validated against the schema.
            This includes the metadata such as `created_by`, and `created_on`.

        Parameters
        ----------
        decision_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PanelDecision]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"ska-oso-services/oso/api/v5/pht/panel/decision/{encode_path_param(decision_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PanelDecision,
                    parse_obj_as(
                        type_=PanelDecision,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_panel_decision(
        self,
        decision_id_: str,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PanelDecision]:
        """
        Updates a decision in the ODA.

        Parameters
        ----------
        decision_id_ : str

        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PanelDecision]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"ska-oso-services/oso/api/v5/pht/panel/decision/{encode_path_param(decision_id_)}",
            method="PUT",
            json={
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=Metadata, direction="write"
                ),
                "cycle": cycle,
                "decision_id": decision_id,
                "panel_id": panel_id,
                "prsl_id": prsl_id,
                "score": score,
                "rank": rank,
                "recommendation": recommendation,
                "status": status,
                "excluded_from_decision": excluded_from_decision,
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
                    PanelDecision,
                    parse_obj_as(
                        type_=PanelDecision,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_panel_decisions_for_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[PanelDecision]]:
        """
        Retrieves the latest panel Decision for all proposals from the
        ODA, if available

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PanelDecision]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "ska-oso-services/oso/api/v5/pht/panel/decision/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PanelDecision],
                    parse_obj_as(
                        type_=typing.List[PanelDecision],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
