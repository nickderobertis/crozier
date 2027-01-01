

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .api.client import ApiClient, AsyncApiClient
    from .conversation.client import AsyncConversationClient, ConversationClient
    from .documents.client import AsyncDocumentsClient, DocumentsClient
    from .errand_attachments.client import AsyncErrandAttachmentsClient, ErrandAttachmentsClient
    from .errand_decisions.client import AsyncErrandDecisionsClient, ErrandDecisionsClient
    from .errand_stakeholders.client import AsyncErrandStakeholdersClient, ErrandStakeholdersClient
    from .errand_types.client import AsyncErrandTypesClient, ErrandTypesClient
    from .errands.client import AsyncErrandsClient, ErrandsClient
    from .event_log.client import AsyncEventLogClient, EventLogClient
    from .financial_assistance_approvals.client import (
        AsyncFinancialAssistanceApprovalsClient,
        FinancialAssistanceApprovalsClient,
    )
    from .financial_assistance_calculation.client import (
        AsyncFinancialAssistanceCalculationClient,
        FinancialAssistanceCalculationClient,
    )
    from .financial_assistance_draft_rows.client import (
        AsyncFinancialAssistanceDraftRowsClient,
        FinancialAssistanceDraftRowsClient,
    )
    from .financial_assistance_errands.client import (
        AsyncFinancialAssistanceErrandsClient,
        FinancialAssistanceErrandsClient,
    )
    from .financial_assistance_intake.client import (
        AsyncFinancialAssistanceIntakeClient,
        FinancialAssistanceIntakeClient,
    )
    from .financial_assistance_lifecare_history.client import (
        AsyncFinancialAssistanceLifecareHistoryClient,
        FinancialAssistanceLifecareHistoryClient,
    )
    from .financial_assistance_monitorings.client import (
        AsyncFinancialAssistanceMonitoringsClient,
        FinancialAssistanceMonitoringsClient,
    )
    from .financial_assistance_payment.client import (
        AsyncFinancialAssistancePaymentClient,
        FinancialAssistancePaymentClient,
    )
    from .financial_assistance_warnings.client import (
        AsyncFinancialAssistanceWarningsClient,
        FinancialAssistanceWarningsClient,
    )
    from .journal.client import AsyncJournalClient, JournalClient
    from .metadata.client import AsyncMetadataClient, MetadataClient
    from .namespace_config.client import AsyncNamespaceConfigClient, NamespaceConfigClient
    from .notes.client import AsyncNotesClient, NotesClient
    from .notifications.client import AsyncNotificationsClient, NotificationsClient
    from .permits.client import AsyncPermitsClient, PermitsClient
    from .process_messages.client import AsyncProcessMessagesClient, ProcessMessagesClient
    from .referrals.client import AsyncReferralsClient, ReferralsClient
    from .rpa.client import AsyncRpaClient, RpaClient
    from .statistics.client import AsyncStatisticsClient, StatisticsClient
    from .status_history.client import AsyncStatusHistoryClient, StatusHistoryClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._notifications: typing.Optional[NotificationsClient] = None
        self._financial_assistance_monitorings: typing.Optional[FinancialAssistanceMonitoringsClient] = None
        self._namespace_config: typing.Optional[NamespaceConfigClient] = None
        self._metadata: typing.Optional[MetadataClient] = None
        self._errands: typing.Optional[ErrandsClient] = None
        self._financial_assistance_errands: typing.Optional[FinancialAssistanceErrandsClient] = None
        self._errand_stakeholders: typing.Optional[ErrandStakeholdersClient] = None
        self._rpa: typing.Optional[RpaClient] = None
        self._referrals: typing.Optional[ReferralsClient] = None
        self._process_messages: typing.Optional[ProcessMessagesClient] = None
        self._permits: typing.Optional[PermitsClient] = None
        self._notes: typing.Optional[NotesClient] = None
        self._conversation: typing.Optional[ConversationClient] = None
        self._journal: typing.Optional[JournalClient] = None
        self._documents: typing.Optional[DocumentsClient] = None
        self._errand_decisions: typing.Optional[ErrandDecisionsClient] = None
        self._errand_attachments: typing.Optional[ErrandAttachmentsClient] = None
        self._financial_assistance_warnings: typing.Optional[FinancialAssistanceWarningsClient] = None
        self._financial_assistance_draft_rows: typing.Optional[FinancialAssistanceDraftRowsClient] = None
        self._financial_assistance_payment: typing.Optional[FinancialAssistancePaymentClient] = None
        self._financial_assistance_intake: typing.Optional[FinancialAssistanceIntakeClient] = None
        self._financial_assistance_calculation: typing.Optional[FinancialAssistanceCalculationClient] = None
        self._financial_assistance_approvals: typing.Optional[FinancialAssistanceApprovalsClient] = None
        self._statistics: typing.Optional[StatisticsClient] = None
        self._status_history: typing.Optional[StatusHistoryClient] = None
        self._event_log: typing.Optional[EventLogClient] = None
        self._financial_assistance_lifecare_history: typing.Optional[FinancialAssistanceLifecareHistoryClient] = None
        self._errand_types: typing.Optional[ErrandTypesClient] = None
        self._api: typing.Optional[ApiClient] = None

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import NotificationsClient

            self._notifications = NotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def financial_assistance_monitorings(self):
        if self._financial_assistance_monitorings is None:
            from .financial_assistance_monitorings.client import FinancialAssistanceMonitoringsClient

            self._financial_assistance_monitorings = FinancialAssistanceMonitoringsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_monitorings

    @property
    def namespace_config(self):
        if self._namespace_config is None:
            from .namespace_config.client import NamespaceConfigClient

            self._namespace_config = NamespaceConfigClient(client_wrapper=self._client_wrapper)
        return self._namespace_config

    @property
    def metadata(self):
        if self._metadata is None:
            from .metadata.client import MetadataClient

            self._metadata = MetadataClient(client_wrapper=self._client_wrapper)
        return self._metadata

    @property
    def errands(self):
        if self._errands is None:
            from .errands.client import ErrandsClient

            self._errands = ErrandsClient(client_wrapper=self._client_wrapper)
        return self._errands

    @property
    def financial_assistance_errands(self):
        if self._financial_assistance_errands is None:
            from .financial_assistance_errands.client import FinancialAssistanceErrandsClient

            self._financial_assistance_errands = FinancialAssistanceErrandsClient(client_wrapper=self._client_wrapper)
        return self._financial_assistance_errands

    @property
    def errand_stakeholders(self):
        if self._errand_stakeholders is None:
            from .errand_stakeholders.client import ErrandStakeholdersClient

            self._errand_stakeholders = ErrandStakeholdersClient(client_wrapper=self._client_wrapper)
        return self._errand_stakeholders

    @property
    def rpa(self):
        if self._rpa is None:
            from .rpa.client import RpaClient

            self._rpa = RpaClient(client_wrapper=self._client_wrapper)
        return self._rpa

    @property
    def referrals(self):
        if self._referrals is None:
            from .referrals.client import ReferralsClient

            self._referrals = ReferralsClient(client_wrapper=self._client_wrapper)
        return self._referrals

    @property
    def process_messages(self):
        if self._process_messages is None:
            from .process_messages.client import ProcessMessagesClient

            self._process_messages = ProcessMessagesClient(client_wrapper=self._client_wrapper)
        return self._process_messages

    @property
    def permits(self):
        if self._permits is None:
            from .permits.client import PermitsClient

            self._permits = PermitsClient(client_wrapper=self._client_wrapper)
        return self._permits

    @property
    def notes(self):
        if self._notes is None:
            from .notes.client import NotesClient

            self._notes = NotesClient(client_wrapper=self._client_wrapper)
        return self._notes

    @property
    def conversation(self):
        if self._conversation is None:
            from .conversation.client import ConversationClient

            self._conversation = ConversationClient(client_wrapper=self._client_wrapper)
        return self._conversation

    @property
    def journal(self):
        if self._journal is None:
            from .journal.client import JournalClient

            self._journal = JournalClient(client_wrapper=self._client_wrapper)
        return self._journal

    @property
    def documents(self):
        if self._documents is None:
            from .documents.client import DocumentsClient

            self._documents = DocumentsClient(client_wrapper=self._client_wrapper)
        return self._documents

    @property
    def errand_decisions(self):
        if self._errand_decisions is None:
            from .errand_decisions.client import ErrandDecisionsClient

            self._errand_decisions = ErrandDecisionsClient(client_wrapper=self._client_wrapper)
        return self._errand_decisions

    @property
    def errand_attachments(self):
        if self._errand_attachments is None:
            from .errand_attachments.client import ErrandAttachmentsClient

            self._errand_attachments = ErrandAttachmentsClient(client_wrapper=self._client_wrapper)
        return self._errand_attachments

    @property
    def financial_assistance_warnings(self):
        if self._financial_assistance_warnings is None:
            from .financial_assistance_warnings.client import FinancialAssistanceWarningsClient

            self._financial_assistance_warnings = FinancialAssistanceWarningsClient(client_wrapper=self._client_wrapper)
        return self._financial_assistance_warnings

    @property
    def financial_assistance_draft_rows(self):
        if self._financial_assistance_draft_rows is None:
            from .financial_assistance_draft_rows.client import FinancialAssistanceDraftRowsClient

            self._financial_assistance_draft_rows = FinancialAssistanceDraftRowsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_draft_rows

    @property
    def financial_assistance_payment(self):
        if self._financial_assistance_payment is None:
            from .financial_assistance_payment.client import FinancialAssistancePaymentClient

            self._financial_assistance_payment = FinancialAssistancePaymentClient(client_wrapper=self._client_wrapper)
        return self._financial_assistance_payment

    @property
    def financial_assistance_intake(self):
        if self._financial_assistance_intake is None:
            from .financial_assistance_intake.client import FinancialAssistanceIntakeClient

            self._financial_assistance_intake = FinancialAssistanceIntakeClient(client_wrapper=self._client_wrapper)
        return self._financial_assistance_intake

    @property
    def financial_assistance_calculation(self):
        if self._financial_assistance_calculation is None:
            from .financial_assistance_calculation.client import FinancialAssistanceCalculationClient

            self._financial_assistance_calculation = FinancialAssistanceCalculationClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_calculation

    @property
    def financial_assistance_approvals(self):
        if self._financial_assistance_approvals is None:
            from .financial_assistance_approvals.client import FinancialAssistanceApprovalsClient

            self._financial_assistance_approvals = FinancialAssistanceApprovalsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_approvals

    @property
    def statistics(self):
        if self._statistics is None:
            from .statistics.client import StatisticsClient

            self._statistics = StatisticsClient(client_wrapper=self._client_wrapper)
        return self._statistics

    @property
    def status_history(self):
        if self._status_history is None:
            from .status_history.client import StatusHistoryClient

            self._status_history = StatusHistoryClient(client_wrapper=self._client_wrapper)
        return self._status_history

    @property
    def event_log(self):
        if self._event_log is None:
            from .event_log.client import EventLogClient

            self._event_log = EventLogClient(client_wrapper=self._client_wrapper)
        return self._event_log

    @property
    def financial_assistance_lifecare_history(self):
        if self._financial_assistance_lifecare_history is None:
            from .financial_assistance_lifecare_history.client import (
                FinancialAssistanceLifecareHistoryClient,
            )

            self._financial_assistance_lifecare_history = FinancialAssistanceLifecareHistoryClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_lifecare_history

    @property
    def errand_types(self):
        if self._errand_types is None:
            from .errand_types.client import ErrandTypesClient

            self._errand_types = ErrandTypesClient(client_wrapper=self._client_wrapper)
        return self._errand_types

    @property
    def api(self):
        if self._api is None:
            from .api.client import ApiClient

            self._api = ApiClient(client_wrapper=self._client_wrapper)
        return self._api


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._notifications: typing.Optional[AsyncNotificationsClient] = None
        self._financial_assistance_monitorings: typing.Optional[AsyncFinancialAssistanceMonitoringsClient] = None
        self._namespace_config: typing.Optional[AsyncNamespaceConfigClient] = None
        self._metadata: typing.Optional[AsyncMetadataClient] = None
        self._errands: typing.Optional[AsyncErrandsClient] = None
        self._financial_assistance_errands: typing.Optional[AsyncFinancialAssistanceErrandsClient] = None
        self._errand_stakeholders: typing.Optional[AsyncErrandStakeholdersClient] = None
        self._rpa: typing.Optional[AsyncRpaClient] = None
        self._referrals: typing.Optional[AsyncReferralsClient] = None
        self._process_messages: typing.Optional[AsyncProcessMessagesClient] = None
        self._permits: typing.Optional[AsyncPermitsClient] = None
        self._notes: typing.Optional[AsyncNotesClient] = None
        self._conversation: typing.Optional[AsyncConversationClient] = None
        self._journal: typing.Optional[AsyncJournalClient] = None
        self._documents: typing.Optional[AsyncDocumentsClient] = None
        self._errand_decisions: typing.Optional[AsyncErrandDecisionsClient] = None
        self._errand_attachments: typing.Optional[AsyncErrandAttachmentsClient] = None
        self._financial_assistance_warnings: typing.Optional[AsyncFinancialAssistanceWarningsClient] = None
        self._financial_assistance_draft_rows: typing.Optional[AsyncFinancialAssistanceDraftRowsClient] = None
        self._financial_assistance_payment: typing.Optional[AsyncFinancialAssistancePaymentClient] = None
        self._financial_assistance_intake: typing.Optional[AsyncFinancialAssistanceIntakeClient] = None
        self._financial_assistance_calculation: typing.Optional[AsyncFinancialAssistanceCalculationClient] = None
        self._financial_assistance_approvals: typing.Optional[AsyncFinancialAssistanceApprovalsClient] = None
        self._statistics: typing.Optional[AsyncStatisticsClient] = None
        self._status_history: typing.Optional[AsyncStatusHistoryClient] = None
        self._event_log: typing.Optional[AsyncEventLogClient] = None
        self._financial_assistance_lifecare_history: typing.Optional[AsyncFinancialAssistanceLifecareHistoryClient] = (
            None
        )
        self._errand_types: typing.Optional[AsyncErrandTypesClient] = None
        self._api: typing.Optional[AsyncApiClient] = None

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import AsyncNotificationsClient

            self._notifications = AsyncNotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def financial_assistance_monitorings(self):
        if self._financial_assistance_monitorings is None:
            from .financial_assistance_monitorings.client import AsyncFinancialAssistanceMonitoringsClient

            self._financial_assistance_monitorings = AsyncFinancialAssistanceMonitoringsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_monitorings

    @property
    def namespace_config(self):
        if self._namespace_config is None:
            from .namespace_config.client import AsyncNamespaceConfigClient

            self._namespace_config = AsyncNamespaceConfigClient(client_wrapper=self._client_wrapper)
        return self._namespace_config

    @property
    def metadata(self):
        if self._metadata is None:
            from .metadata.client import AsyncMetadataClient

            self._metadata = AsyncMetadataClient(client_wrapper=self._client_wrapper)
        return self._metadata

    @property
    def errands(self):
        if self._errands is None:
            from .errands.client import AsyncErrandsClient

            self._errands = AsyncErrandsClient(client_wrapper=self._client_wrapper)
        return self._errands

    @property
    def financial_assistance_errands(self):
        if self._financial_assistance_errands is None:
            from .financial_assistance_errands.client import AsyncFinancialAssistanceErrandsClient

            self._financial_assistance_errands = AsyncFinancialAssistanceErrandsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_errands

    @property
    def errand_stakeholders(self):
        if self._errand_stakeholders is None:
            from .errand_stakeholders.client import AsyncErrandStakeholdersClient

            self._errand_stakeholders = AsyncErrandStakeholdersClient(client_wrapper=self._client_wrapper)
        return self._errand_stakeholders

    @property
    def rpa(self):
        if self._rpa is None:
            from .rpa.client import AsyncRpaClient

            self._rpa = AsyncRpaClient(client_wrapper=self._client_wrapper)
        return self._rpa

    @property
    def referrals(self):
        if self._referrals is None:
            from .referrals.client import AsyncReferralsClient

            self._referrals = AsyncReferralsClient(client_wrapper=self._client_wrapper)
        return self._referrals

    @property
    def process_messages(self):
        if self._process_messages is None:
            from .process_messages.client import AsyncProcessMessagesClient

            self._process_messages = AsyncProcessMessagesClient(client_wrapper=self._client_wrapper)
        return self._process_messages

    @property
    def permits(self):
        if self._permits is None:
            from .permits.client import AsyncPermitsClient

            self._permits = AsyncPermitsClient(client_wrapper=self._client_wrapper)
        return self._permits

    @property
    def notes(self):
        if self._notes is None:
            from .notes.client import AsyncNotesClient

            self._notes = AsyncNotesClient(client_wrapper=self._client_wrapper)
        return self._notes

    @property
    def conversation(self):
        if self._conversation is None:
            from .conversation.client import AsyncConversationClient

            self._conversation = AsyncConversationClient(client_wrapper=self._client_wrapper)
        return self._conversation

    @property
    def journal(self):
        if self._journal is None:
            from .journal.client import AsyncJournalClient

            self._journal = AsyncJournalClient(client_wrapper=self._client_wrapper)
        return self._journal

    @property
    def documents(self):
        if self._documents is None:
            from .documents.client import AsyncDocumentsClient

            self._documents = AsyncDocumentsClient(client_wrapper=self._client_wrapper)
        return self._documents

    @property
    def errand_decisions(self):
        if self._errand_decisions is None:
            from .errand_decisions.client import AsyncErrandDecisionsClient

            self._errand_decisions = AsyncErrandDecisionsClient(client_wrapper=self._client_wrapper)
        return self._errand_decisions

    @property
    def errand_attachments(self):
        if self._errand_attachments is None:
            from .errand_attachments.client import AsyncErrandAttachmentsClient

            self._errand_attachments = AsyncErrandAttachmentsClient(client_wrapper=self._client_wrapper)
        return self._errand_attachments

    @property
    def financial_assistance_warnings(self):
        if self._financial_assistance_warnings is None:
            from .financial_assistance_warnings.client import AsyncFinancialAssistanceWarningsClient

            self._financial_assistance_warnings = AsyncFinancialAssistanceWarningsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_warnings

    @property
    def financial_assistance_draft_rows(self):
        if self._financial_assistance_draft_rows is None:
            from .financial_assistance_draft_rows.client import AsyncFinancialAssistanceDraftRowsClient

            self._financial_assistance_draft_rows = AsyncFinancialAssistanceDraftRowsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_draft_rows

    @property
    def financial_assistance_payment(self):
        if self._financial_assistance_payment is None:
            from .financial_assistance_payment.client import AsyncFinancialAssistancePaymentClient

            self._financial_assistance_payment = AsyncFinancialAssistancePaymentClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_payment

    @property
    def financial_assistance_intake(self):
        if self._financial_assistance_intake is None:
            from .financial_assistance_intake.client import AsyncFinancialAssistanceIntakeClient

            self._financial_assistance_intake = AsyncFinancialAssistanceIntakeClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_intake

    @property
    def financial_assistance_calculation(self):
        if self._financial_assistance_calculation is None:
            from .financial_assistance_calculation.client import AsyncFinancialAssistanceCalculationClient

            self._financial_assistance_calculation = AsyncFinancialAssistanceCalculationClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_calculation

    @property
    def financial_assistance_approvals(self):
        if self._financial_assistance_approvals is None:
            from .financial_assistance_approvals.client import AsyncFinancialAssistanceApprovalsClient

            self._financial_assistance_approvals = AsyncFinancialAssistanceApprovalsClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_approvals

    @property
    def statistics(self):
        if self._statistics is None:
            from .statistics.client import AsyncStatisticsClient

            self._statistics = AsyncStatisticsClient(client_wrapper=self._client_wrapper)
        return self._statistics

    @property
    def status_history(self):
        if self._status_history is None:
            from .status_history.client import AsyncStatusHistoryClient

            self._status_history = AsyncStatusHistoryClient(client_wrapper=self._client_wrapper)
        return self._status_history

    @property
    def event_log(self):
        if self._event_log is None:
            from .event_log.client import AsyncEventLogClient

            self._event_log = AsyncEventLogClient(client_wrapper=self._client_wrapper)
        return self._event_log

    @property
    def financial_assistance_lifecare_history(self):
        if self._financial_assistance_lifecare_history is None:
            from .financial_assistance_lifecare_history.client import (
                AsyncFinancialAssistanceLifecareHistoryClient,
            )

            self._financial_assistance_lifecare_history = AsyncFinancialAssistanceLifecareHistoryClient(
                client_wrapper=self._client_wrapper
            )
        return self._financial_assistance_lifecare_history

    @property
    def errand_types(self):
        if self._errand_types is None:
            from .errand_types.client import AsyncErrandTypesClient

            self._errand_types = AsyncErrandTypesClient(client_wrapper=self._client_wrapper)
        return self._errand_types

    @property
    def api(self):
        if self._api is None:
            from .api.client import AsyncApiClient

            self._api = AsyncApiClient(client_wrapper=self._client_wrapper)
        return self._api


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
