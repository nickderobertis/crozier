

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.audit_log_event_type import AuditLogEventType
from ..types.list_audit_logs_request_effective_at import ListAuditLogsRequestEffectiveAt
from ..types.list_audit_logs_response import ListAuditLogsResponse
from .raw_client import AsyncRawAuditLogsClient, RawAuditLogsClient


class AuditLogsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuditLogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuditLogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuditLogsClient
        """
        return self._raw_client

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
    ) -> ListAuditLogsResponse:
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
        ListAuditLogsResponse
            Audit logs listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.audit_logs.list_audit_logs()
        """
        _response = self._raw_client.list_audit_logs(
            effective_at=effective_at,
            project_ids=project_ids,
            event_types=event_types,
            actor_ids=actor_ids,
            actor_emails=actor_emails,
            resource_ids=resource_ids,
            limit=limit,
            after=after,
            before=before,
            request_options=request_options,
        )
        return _response.data


class AsyncAuditLogsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuditLogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuditLogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuditLogsClient
        """
        return self._raw_client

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
    ) -> ListAuditLogsResponse:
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
        ListAuditLogsResponse
            Audit logs listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audit_logs.list_audit_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_audit_logs(
            effective_at=effective_at,
            project_ids=project_ids,
            event_types=event_types,
            actor_ids=actor_ids,
            actor_emails=actor_emails,
            resource_ids=resource_ids,
            limit=limit,
            after=after,
            before=before,
            request_options=request_options,
        )
        return _response.data
