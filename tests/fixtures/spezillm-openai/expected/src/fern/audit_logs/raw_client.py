

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.audit_log_event_type import AuditLogEventType
from ..types.list_audit_logs_request_effective_at import ListAuditLogsRequestEffectiveAt
from ..types.list_audit_logs_response import ListAuditLogsResponse
from pydantic import ValidationError


class RawAuditLogsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_audit_logs(
        self,
        *,
        effective_at: typing.Optional[ListAuditLogsRequestEffectiveAt] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event_types: typing.Optional[typing.Union[AuditLogEventType, typing.Sequence[AuditLogEventType]]] = None,
        actor_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        actor_emails: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        resource_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListAuditLogsResponse]:
        """
        Parameters
        ----------
        effective_at : typing.Optional[ListAuditLogsRequestEffectiveAt]
            Return only events whose `effective_at` (Unix seconds) is in this range.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events for these projects.

        event_types : typing.Optional[typing.Union[AuditLogEventType, typing.Sequence[AuditLogEventType]]]
            Return only events with a `type` in one of these values. For example, `project.created`. For all options, see the documentation for the [audit log object](/docs/api-reference/audit-logs/object).

        actor_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events performed by these actors. Can be a user ID, a service account ID, or an api key tracking ID.

        actor_emails : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events performed by users with these emails.

        resource_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events performed on these targets. For example, a project ID updated.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListAuditLogsResponse]
            Audit logs listed successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/audit_logs",
            method="GET",
            params={
                "effective_at": convert_and_respect_annotation_metadata(
                    object_=effective_at, annotation=ListAuditLogsRequestEffectiveAt, direction="write"
                ),
                "project_ids[]": project_ids,
                "event_types[]": event_types,
                "actor_ids[]": actor_ids,
                "actor_emails[]": actor_emails,
                "resource_ids[]": resource_ids,
                "limit": limit,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAuditLogsResponse,
                    parse_obj_as(
                        type_=ListAuditLogsResponse,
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


class AsyncRawAuditLogsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_audit_logs(
        self,
        *,
        effective_at: typing.Optional[ListAuditLogsRequestEffectiveAt] = None,
        project_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event_types: typing.Optional[typing.Union[AuditLogEventType, typing.Sequence[AuditLogEventType]]] = None,
        actor_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        actor_emails: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        resource_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListAuditLogsResponse]:
        """
        Parameters
        ----------
        effective_at : typing.Optional[ListAuditLogsRequestEffectiveAt]
            Return only events whose `effective_at` (Unix seconds) is in this range.

        project_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events for these projects.

        event_types : typing.Optional[typing.Union[AuditLogEventType, typing.Sequence[AuditLogEventType]]]
            Return only events with a `type` in one of these values. For example, `project.created`. For all options, see the documentation for the [audit log object](/docs/api-reference/audit-logs/object).

        actor_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events performed by these actors. Can be a user ID, a service account ID, or an api key tracking ID.

        actor_emails : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events performed by users with these emails.

        resource_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Return only events performed on these targets. For example, a project ID updated.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListAuditLogsResponse]
            Audit logs listed successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/audit_logs",
            method="GET",
            params={
                "effective_at": convert_and_respect_annotation_metadata(
                    object_=effective_at, annotation=ListAuditLogsRequestEffectiveAt, direction="write"
                ),
                "project_ids[]": project_ids,
                "event_types[]": event_types,
                "actor_ids[]": actor_ids,
                "actor_emails[]": actor_emails,
                "resource_ids[]": resource_ids,
                "limit": limit,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAuditLogsResponse,
                    parse_obj_as(
                        type_=ListAuditLogsResponse,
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
