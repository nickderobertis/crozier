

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
from ..errors.client_request_error import ClientRequestError
from ..types.error_envelope import ErrorEnvelope
from ..types.fixed_offset_rule import FixedOffsetRule
from ..types.grouping_rule import GroupingRule
from ..types.paginated_change_history import PaginatedChangeHistory
from ..types.paginated_rule_list import PaginatedRuleList
from ..types.r_rule import RRule
from ..types.relative_offset_rule import RelativeOffsetRule
from ..types.rule import Rule
from ..types.rule_preview_request import RulePreviewRequest
from ..types.rule_preview_response import RulePreviewResponse
from ..types.rule_request_rule_type import RuleRequestRuleType
from .types.patched_rule_request_rule_type import PatchedRuleRequestRuleType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSchedulingRulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_rules(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedRuleList]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedRuleList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "scheduling-rules",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "ordering": ordering,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedRuleList,
                    parse_obj_as(
                        type_=PaginatedRuleList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_rule(
        self,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]

        """
        _response = self._client_wrapper.httpx_client.request(
            "scheduling-rules",
            method="POST",
            json={
                "id": id,
                "title": title,
                "ruleType": rule_type,
                "rrule": convert_and_respect_annotation_metadata(
                    object_=rrule, annotation=typing.Optional[RRule], direction="write"
                ),
                "groupingRule": convert_and_respect_annotation_metadata(
                    object_=grouping_rule, annotation=typing.Optional[GroupingRule], direction="write"
                ),
                "fixedOffsetRule": convert_and_respect_annotation_metadata(
                    object_=fixed_offset_rule, annotation=typing.Optional[FixedOffsetRule], direction="write"
                ),
                "relativeOffsetRule": convert_and_respect_annotation_metadata(
                    object_=relative_offset_rule, annotation=typing.Optional[RelativeOffsetRule], direction="write"
                ),
                "businessCalendar": business_calendar,
                "description": description,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Rule]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_rule(
        self,
        id_: str,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this rule.

        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "title": title,
                "ruleType": rule_type,
                "rrule": convert_and_respect_annotation_metadata(
                    object_=rrule, annotation=typing.Optional[RRule], direction="write"
                ),
                "groupingRule": convert_and_respect_annotation_metadata(
                    object_=grouping_rule, annotation=typing.Optional[GroupingRule], direction="write"
                ),
                "fixedOffsetRule": convert_and_respect_annotation_metadata(
                    object_=fixed_offset_rule, annotation=typing.Optional[FixedOffsetRule], direction="write"
                ),
                "relativeOffsetRule": convert_and_respect_annotation_metadata(
                    object_=relative_offset_rule, annotation=typing.Optional[RelativeOffsetRule], direction="write"
                ),
                "businessCalendar": business_calendar,
                "description": description,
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def patch_rule(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        rule_type: typing.Optional[PatchedRuleRequestRuleType] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this rule.

        id : typing.Optional[str]

        title : typing.Optional[str]

        rule_type : typing.Optional[PatchedRuleRequestRuleType]
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "ruleType": rule_type,
                "rrule": convert_and_respect_annotation_metadata(
                    object_=rrule, annotation=typing.Optional[RRule], direction="write"
                ),
                "groupingRule": convert_and_respect_annotation_metadata(
                    object_=grouping_rule, annotation=typing.Optional[GroupingRule], direction="write"
                ),
                "fixedOffsetRule": convert_and_respect_annotation_metadata(
                    object_=fixed_offset_rule, annotation=typing.Optional[FixedOffsetRule], direction="write"
                ),
                "relativeOffsetRule": convert_and_respect_annotation_metadata(
                    object_=relative_offset_rule, annotation=typing.Optional[RelativeOffsetRule], direction="write"
                ),
                "businessCalendar": business_calendar,
                "description": description,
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def duplicate_rule(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/duplicate",
            method="POST",
            json={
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_rule_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PaginatedChangeHistory]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedChangeHistory]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedChangeHistory,
                    parse_obj_as(
                        type_=PaginatedChangeHistory,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Rule]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/history/{encode_path_param(version)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def restore_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Rule]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/history/{encode_path_param(version)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def preview_rule(
        self, *, request: RulePreviewRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RulePreviewResponse]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request : RulePreviewRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RulePreviewResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "scheduling-rules/preview",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=RulePreviewRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RulePreviewResponse,
                    parse_obj_as(
                        type_=RulePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSchedulingRulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_rules(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedRuleList]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedRuleList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "scheduling-rules",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "ordering": ordering,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedRuleList,
                    parse_obj_as(
                        type_=PaginatedRuleList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_rule(
        self,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "scheduling-rules",
            method="POST",
            json={
                "id": id,
                "title": title,
                "ruleType": rule_type,
                "rrule": convert_and_respect_annotation_metadata(
                    object_=rrule, annotation=typing.Optional[RRule], direction="write"
                ),
                "groupingRule": convert_and_respect_annotation_metadata(
                    object_=grouping_rule, annotation=typing.Optional[GroupingRule], direction="write"
                ),
                "fixedOffsetRule": convert_and_respect_annotation_metadata(
                    object_=fixed_offset_rule, annotation=typing.Optional[FixedOffsetRule], direction="write"
                ),
                "relativeOffsetRule": convert_and_respect_annotation_metadata(
                    object_=relative_offset_rule, annotation=typing.Optional[RelativeOffsetRule], direction="write"
                ),
                "businessCalendar": business_calendar,
                "description": description,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_rule(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Rule]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_rule(
        self,
        id_: str,
        *,
        title: str,
        rule_type: RuleRequestRuleType,
        id: typing.Optional[str] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this rule.

        title : str

        rule_type : RuleRequestRuleType
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        id : typing.Optional[str]

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "title": title,
                "ruleType": rule_type,
                "rrule": convert_and_respect_annotation_metadata(
                    object_=rrule, annotation=typing.Optional[RRule], direction="write"
                ),
                "groupingRule": convert_and_respect_annotation_metadata(
                    object_=grouping_rule, annotation=typing.Optional[GroupingRule], direction="write"
                ),
                "fixedOffsetRule": convert_and_respect_annotation_metadata(
                    object_=fixed_offset_rule, annotation=typing.Optional[FixedOffsetRule], direction="write"
                ),
                "relativeOffsetRule": convert_and_respect_annotation_metadata(
                    object_=relative_offset_rule, annotation=typing.Optional[RelativeOffsetRule], direction="write"
                ),
                "businessCalendar": business_calendar,
                "description": description,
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_rule(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def patch_rule(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        rule_type: typing.Optional[PatchedRuleRequestRuleType] = OMIT,
        rrule: typing.Optional[RRule] = OMIT,
        grouping_rule: typing.Optional[GroupingRule] = OMIT,
        fixed_offset_rule: typing.Optional[FixedOffsetRule] = OMIT,
        relative_offset_rule: typing.Optional[RelativeOffsetRule] = OMIT,
        business_calendar: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this rule.

        id : typing.Optional[str]

        title : typing.Optional[str]

        rule_type : typing.Optional[PatchedRuleRequestRuleType]
            * `rrule` - rrule
            * `grouping` - grouping
            * `fixed_offset` - fixed_offset
            * `relative_offset` - relative_offset

        rrule : typing.Optional[RRule]

        grouping_rule : typing.Optional[GroupingRule]

        fixed_offset_rule : typing.Optional[FixedOffsetRule]

        relative_offset_rule : typing.Optional[RelativeOffsetRule]

        business_calendar : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "ruleType": rule_type,
                "rrule": convert_and_respect_annotation_metadata(
                    object_=rrule, annotation=typing.Optional[RRule], direction="write"
                ),
                "groupingRule": convert_and_respect_annotation_metadata(
                    object_=grouping_rule, annotation=typing.Optional[GroupingRule], direction="write"
                ),
                "fixedOffsetRule": convert_and_respect_annotation_metadata(
                    object_=fixed_offset_rule, annotation=typing.Optional[FixedOffsetRule], direction="write"
                ),
                "relativeOffsetRule": convert_and_respect_annotation_metadata(
                    object_=relative_offset_rule, annotation=typing.Optional[RelativeOffsetRule], direction="write"
                ),
                "businessCalendar": business_calendar,
                "description": description,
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def duplicate_rule(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/duplicate",
            method="POST",
            json={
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
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_rule_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PaginatedChangeHistory]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedChangeHistory]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedChangeHistory,
                    parse_obj_as(
                        type_=PaginatedChangeHistory,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Rule]:
        """
        **Required scope:** automation:rules:read

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/history/{encode_path_param(version)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def restore_rule_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Rule]:
        """
        **Required scope:** automation:rules:write

        Parameters
        ----------
        id : str
            A UUID string identifying this rule.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Rule]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"scheduling-rules/{encode_path_param(id)}/history/{encode_path_param(version)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Rule,
                    parse_obj_as(
                        type_=Rule,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def preview_rule(
        self, *, request: RulePreviewRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RulePreviewResponse]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request : RulePreviewRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RulePreviewResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "scheduling-rules/preview",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=RulePreviewRequest, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RulePreviewResponse,
                    parse_obj_as(
                        type_=RulePreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
