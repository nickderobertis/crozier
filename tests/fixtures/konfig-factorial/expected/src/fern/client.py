

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .ats_applications.client import AsyncAtsApplicationsClient, AtsApplicationsClient
    from .ats_candidates.client import AsyncAtsCandidatesClient, AtsCandidatesClient
    from .ats_job_postings.client import AsyncAtsJobPostingsClient, AtsJobPostingsClient
    from .ats_messages.client import AsyncAtsMessagesClient, AtsMessagesClient
    from .core_bulk.client import AsyncCoreBulkClient, CoreBulkClient
    from .core_custom_fields.client import AsyncCoreCustomFieldsClient, CoreCustomFieldsClient
    from .core_custom_tables.client import AsyncCoreCustomTablesClient, CoreCustomTablesClient
    from .core_employees_v1.client import AsyncCoreEmployeesV1Client, CoreEmployeesV1Client
    from .core_employees_v2.client import AsyncCoreEmployeesV2Client, CoreEmployeesV2Client
    from .core_events.client import AsyncCoreEventsClient, CoreEventsClient
    from .core_files_documents.client import AsyncCoreFilesDocumentsClient, CoreFilesDocumentsClient
    from .core_files_folders.client import AsyncCoreFilesFoldersClient, CoreFilesFoldersClient
    from .core_holidays.client import AsyncCoreHolidaysClient, CoreHolidaysClient
    from .core_keys.client import AsyncCoreKeysClient, CoreKeysClient
    from .core_legal_entities.client import AsyncCoreLegalEntitiesClient, CoreLegalEntitiesClient
    from .core_locations.client import AsyncCoreLocationsClient, CoreLocationsClient
    from .core_me.client import AsyncCoreMeClient, CoreMeClient
    from .core_posts.client import AsyncCorePostsClient, CorePostsClient
    from .core_tasks.client import AsyncCoreTasksClient, CoreTasksClient
    from .core_teams.client import AsyncCoreTeamsClient, CoreTeamsClient
    from .core_webhooks.client import AsyncCoreWebhooksClient, CoreWebhooksClient
    from .core_webhooks_v2.client import AsyncCoreWebhooksV2Client, CoreWebhooksV2Client
    from .core_workplaces_v2.client import AsyncCoreWorkplacesV2Client, CoreWorkplacesV2Client
    from .custom_fields_v2.client import AsyncCustomFieldsV2Client, CustomFieldsV2Client
    from .finance_expenses.client import AsyncFinanceExpensesClient, FinanceExpensesClient
    from .payroll_additional_compensations.client import (
        AsyncPayrollAdditionalCompensationsClient,
        PayrollAdditionalCompensationsClient,
    )
    from .payroll_contracts.client import AsyncPayrollContractsClient, PayrollContractsClient
    from .payroll_family_situations.client import AsyncPayrollFamilySituationsClient, PayrollFamilySituationsClient
    from .payroll_integrations_codes.client import AsyncPayrollIntegrationsCodesClient, PayrollIntegrationsCodesClient
    from .payroll_supplements.client import AsyncPayrollSupplementsClient, PayrollSupplementsClient
    from .payroll_taxonomies.client import AsyncPayrollTaxonomiesClient, PayrollTaxonomiesClient
    from .time_attendance_v1.client import AsyncTimeAttendanceV1Client, TimeAttendanceV1Client
    from .time_attendance_v2.client import AsyncTimeAttendanceV2Client, TimeAttendanceV2Client
    from .time_breaks.client import AsyncTimeBreaksClient, TimeBreaksClient
    from .time_breaks_configurations_for_dates.client import (
        AsyncTimeBreaksConfigurationsForDatesClient,
        TimeBreaksConfigurationsForDatesClient,
    )
    from .time_leave_types.client import AsyncTimeLeaveTypesClient, TimeLeaveTypesClient
    from .time_leaves_v1.client import AsyncTimeLeavesV1Client, TimeLeavesV1Client
    from .time_leaves_v2.client import AsyncTimeLeavesV2Client, TimeLeavesV2Client
    from .time_shift_management.client import AsyncTimeShiftManagementClient, TimeShiftManagementClient
    from .time_timeoff_policies.client import AsyncTimeTimeoffPoliciesClient, TimeTimeoffPoliciesClient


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



    api_key : str
    token : typing.Union[str, typing.Callable[[], str]]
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

    client = FernApi(
        api_key="YOUR_API_KEY",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
        token: typing.Union[str, typing.Callable[[], str]],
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
            api_key=api_key,
            token=token,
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
        self._core_employees_v1: typing.Optional[CoreEmployeesV1Client] = None
        self._core_employees_v2: typing.Optional[CoreEmployeesV2Client] = None
        self._core_webhooks_v2: typing.Optional[CoreWebhooksV2Client] = None
        self._core_me: typing.Optional[CoreMeClient] = None
        self._core_locations: typing.Optional[CoreLocationsClient] = None
        self._core_holidays: typing.Optional[CoreHolidaysClient] = None
        self._core_teams: typing.Optional[CoreTeamsClient] = None
        self._core_files_folders: typing.Optional[CoreFilesFoldersClient] = None
        self._core_files_documents: typing.Optional[CoreFilesDocumentsClient] = None
        self._core_legal_entities: typing.Optional[CoreLegalEntitiesClient] = None
        self._core_keys: typing.Optional[CoreKeysClient] = None
        self._core_tasks: typing.Optional[CoreTasksClient] = None
        self._time_attendance_v1: typing.Optional[TimeAttendanceV1Client] = None
        self._time_attendance_v2: typing.Optional[TimeAttendanceV2Client] = None
        self._time_leave_types: typing.Optional[TimeLeaveTypesClient] = None
        self._time_leaves_v1: typing.Optional[TimeLeavesV1Client] = None
        self._time_leaves_v2: typing.Optional[TimeLeavesV2Client] = None
        self._payroll_family_situations: typing.Optional[PayrollFamilySituationsClient] = None
        self._core_custom_fields: typing.Optional[CoreCustomFieldsClient] = None
        self._core_posts: typing.Optional[CorePostsClient] = None
        self._ats_job_postings: typing.Optional[AtsJobPostingsClient] = None
        self._ats_candidates: typing.Optional[AtsCandidatesClient] = None
        self._payroll_contracts: typing.Optional[PayrollContractsClient] = None
        self._payroll_supplements: typing.Optional[PayrollSupplementsClient] = None
        self._payroll_integrations_codes: typing.Optional[PayrollIntegrationsCodesClient] = None
        self._time_shift_management: typing.Optional[TimeShiftManagementClient] = None
        self._time_breaks: typing.Optional[TimeBreaksClient] = None
        self._time_breaks_configurations_for_dates: typing.Optional[TimeBreaksConfigurationsForDatesClient] = None
        self._ats_applications: typing.Optional[AtsApplicationsClient] = None
        self._ats_messages: typing.Optional[AtsMessagesClient] = None
        self._core_bulk: typing.Optional[CoreBulkClient] = None
        self._core_custom_tables: typing.Optional[CoreCustomTablesClient] = None
        self._core_events: typing.Optional[CoreEventsClient] = None
        self._core_webhooks: typing.Optional[CoreWebhooksClient] = None
        self._time_timeoff_policies: typing.Optional[TimeTimeoffPoliciesClient] = None
        self._finance_expenses: typing.Optional[FinanceExpensesClient] = None
        self._payroll_additional_compensations: typing.Optional[PayrollAdditionalCompensationsClient] = None
        self._payroll_taxonomies: typing.Optional[PayrollTaxonomiesClient] = None
        self._core_workplaces_v2: typing.Optional[CoreWorkplacesV2Client] = None
        self._custom_fields_v2: typing.Optional[CustomFieldsV2Client] = None

    @property
    def core_employees_v1(self):
        if self._core_employees_v1 is None:
            from .core_employees_v1.client import CoreEmployeesV1Client

            self._core_employees_v1 = CoreEmployeesV1Client(client_wrapper=self._client_wrapper)
        return self._core_employees_v1

    @property
    def core_employees_v2(self):
        if self._core_employees_v2 is None:
            from .core_employees_v2.client import CoreEmployeesV2Client

            self._core_employees_v2 = CoreEmployeesV2Client(client_wrapper=self._client_wrapper)
        return self._core_employees_v2

    @property
    def core_webhooks_v2(self):
        if self._core_webhooks_v2 is None:
            from .core_webhooks_v2.client import CoreWebhooksV2Client

            self._core_webhooks_v2 = CoreWebhooksV2Client(client_wrapper=self._client_wrapper)
        return self._core_webhooks_v2

    @property
    def core_me(self):
        if self._core_me is None:
            from .core_me.client import CoreMeClient

            self._core_me = CoreMeClient(client_wrapper=self._client_wrapper)
        return self._core_me

    @property
    def core_locations(self):
        if self._core_locations is None:
            from .core_locations.client import CoreLocationsClient

            self._core_locations = CoreLocationsClient(client_wrapper=self._client_wrapper)
        return self._core_locations

    @property
    def core_holidays(self):
        if self._core_holidays is None:
            from .core_holidays.client import CoreHolidaysClient

            self._core_holidays = CoreHolidaysClient(client_wrapper=self._client_wrapper)
        return self._core_holidays

    @property
    def core_teams(self):
        if self._core_teams is None:
            from .core_teams.client import CoreTeamsClient

            self._core_teams = CoreTeamsClient(client_wrapper=self._client_wrapper)
        return self._core_teams

    @property
    def core_files_folders(self):
        if self._core_files_folders is None:
            from .core_files_folders.client import CoreFilesFoldersClient

            self._core_files_folders = CoreFilesFoldersClient(client_wrapper=self._client_wrapper)
        return self._core_files_folders

    @property
    def core_files_documents(self):
        if self._core_files_documents is None:
            from .core_files_documents.client import CoreFilesDocumentsClient

            self._core_files_documents = CoreFilesDocumentsClient(client_wrapper=self._client_wrapper)
        return self._core_files_documents

    @property
    def core_legal_entities(self):
        if self._core_legal_entities is None:
            from .core_legal_entities.client import CoreLegalEntitiesClient

            self._core_legal_entities = CoreLegalEntitiesClient(client_wrapper=self._client_wrapper)
        return self._core_legal_entities

    @property
    def core_keys(self):
        if self._core_keys is None:
            from .core_keys.client import CoreKeysClient

            self._core_keys = CoreKeysClient(client_wrapper=self._client_wrapper)
        return self._core_keys

    @property
    def core_tasks(self):
        if self._core_tasks is None:
            from .core_tasks.client import CoreTasksClient

            self._core_tasks = CoreTasksClient(client_wrapper=self._client_wrapper)
        return self._core_tasks

    @property
    def time_attendance_v1(self):
        if self._time_attendance_v1 is None:
            from .time_attendance_v1.client import TimeAttendanceV1Client

            self._time_attendance_v1 = TimeAttendanceV1Client(client_wrapper=self._client_wrapper)
        return self._time_attendance_v1

    @property
    def time_attendance_v2(self):
        if self._time_attendance_v2 is None:
            from .time_attendance_v2.client import TimeAttendanceV2Client

            self._time_attendance_v2 = TimeAttendanceV2Client(client_wrapper=self._client_wrapper)
        return self._time_attendance_v2

    @property
    def time_leave_types(self):
        if self._time_leave_types is None:
            from .time_leave_types.client import TimeLeaveTypesClient

            self._time_leave_types = TimeLeaveTypesClient(client_wrapper=self._client_wrapper)
        return self._time_leave_types

    @property
    def time_leaves_v1(self):
        if self._time_leaves_v1 is None:
            from .time_leaves_v1.client import TimeLeavesV1Client

            self._time_leaves_v1 = TimeLeavesV1Client(client_wrapper=self._client_wrapper)
        return self._time_leaves_v1

    @property
    def time_leaves_v2(self):
        if self._time_leaves_v2 is None:
            from .time_leaves_v2.client import TimeLeavesV2Client

            self._time_leaves_v2 = TimeLeavesV2Client(client_wrapper=self._client_wrapper)
        return self._time_leaves_v2

    @property
    def payroll_family_situations(self):
        if self._payroll_family_situations is None:
            from .payroll_family_situations.client import PayrollFamilySituationsClient

            self._payroll_family_situations = PayrollFamilySituationsClient(client_wrapper=self._client_wrapper)
        return self._payroll_family_situations

    @property
    def core_custom_fields(self):
        if self._core_custom_fields is None:
            from .core_custom_fields.client import CoreCustomFieldsClient

            self._core_custom_fields = CoreCustomFieldsClient(client_wrapper=self._client_wrapper)
        return self._core_custom_fields

    @property
    def core_posts(self):
        if self._core_posts is None:
            from .core_posts.client import CorePostsClient

            self._core_posts = CorePostsClient(client_wrapper=self._client_wrapper)
        return self._core_posts

    @property
    def ats_job_postings(self):
        if self._ats_job_postings is None:
            from .ats_job_postings.client import AtsJobPostingsClient

            self._ats_job_postings = AtsJobPostingsClient(client_wrapper=self._client_wrapper)
        return self._ats_job_postings

    @property
    def ats_candidates(self):
        if self._ats_candidates is None:
            from .ats_candidates.client import AtsCandidatesClient

            self._ats_candidates = AtsCandidatesClient(client_wrapper=self._client_wrapper)
        return self._ats_candidates

    @property
    def payroll_contracts(self):
        if self._payroll_contracts is None:
            from .payroll_contracts.client import PayrollContractsClient

            self._payroll_contracts = PayrollContractsClient(client_wrapper=self._client_wrapper)
        return self._payroll_contracts

    @property
    def payroll_supplements(self):
        if self._payroll_supplements is None:
            from .payroll_supplements.client import PayrollSupplementsClient

            self._payroll_supplements = PayrollSupplementsClient(client_wrapper=self._client_wrapper)
        return self._payroll_supplements

    @property
    def payroll_integrations_codes(self):
        if self._payroll_integrations_codes is None:
            from .payroll_integrations_codes.client import PayrollIntegrationsCodesClient

            self._payroll_integrations_codes = PayrollIntegrationsCodesClient(client_wrapper=self._client_wrapper)
        return self._payroll_integrations_codes

    @property
    def time_shift_management(self):
        if self._time_shift_management is None:
            from .time_shift_management.client import TimeShiftManagementClient

            self._time_shift_management = TimeShiftManagementClient(client_wrapper=self._client_wrapper)
        return self._time_shift_management

    @property
    def time_breaks(self):
        if self._time_breaks is None:
            from .time_breaks.client import TimeBreaksClient

            self._time_breaks = TimeBreaksClient(client_wrapper=self._client_wrapper)
        return self._time_breaks

    @property
    def time_breaks_configurations_for_dates(self):
        if self._time_breaks_configurations_for_dates is None:
            from .time_breaks_configurations_for_dates.client import (
                TimeBreaksConfigurationsForDatesClient,
            )

            self._time_breaks_configurations_for_dates = TimeBreaksConfigurationsForDatesClient(
                client_wrapper=self._client_wrapper
            )
        return self._time_breaks_configurations_for_dates

    @property
    def ats_applications(self):
        if self._ats_applications is None:
            from .ats_applications.client import AtsApplicationsClient

            self._ats_applications = AtsApplicationsClient(client_wrapper=self._client_wrapper)
        return self._ats_applications

    @property
    def ats_messages(self):
        if self._ats_messages is None:
            from .ats_messages.client import AtsMessagesClient

            self._ats_messages = AtsMessagesClient(client_wrapper=self._client_wrapper)
        return self._ats_messages

    @property
    def core_bulk(self):
        if self._core_bulk is None:
            from .core_bulk.client import CoreBulkClient

            self._core_bulk = CoreBulkClient(client_wrapper=self._client_wrapper)
        return self._core_bulk

    @property
    def core_custom_tables(self):
        if self._core_custom_tables is None:
            from .core_custom_tables.client import CoreCustomTablesClient

            self._core_custom_tables = CoreCustomTablesClient(client_wrapper=self._client_wrapper)
        return self._core_custom_tables

    @property
    def core_events(self):
        if self._core_events is None:
            from .core_events.client import CoreEventsClient

            self._core_events = CoreEventsClient(client_wrapper=self._client_wrapper)
        return self._core_events

    @property
    def core_webhooks(self):
        if self._core_webhooks is None:
            from .core_webhooks.client import CoreWebhooksClient

            self._core_webhooks = CoreWebhooksClient(client_wrapper=self._client_wrapper)
        return self._core_webhooks

    @property
    def time_timeoff_policies(self):
        if self._time_timeoff_policies is None:
            from .time_timeoff_policies.client import TimeTimeoffPoliciesClient

            self._time_timeoff_policies = TimeTimeoffPoliciesClient(client_wrapper=self._client_wrapper)
        return self._time_timeoff_policies

    @property
    def finance_expenses(self):
        if self._finance_expenses is None:
            from .finance_expenses.client import FinanceExpensesClient

            self._finance_expenses = FinanceExpensesClient(client_wrapper=self._client_wrapper)
        return self._finance_expenses

    @property
    def payroll_additional_compensations(self):
        if self._payroll_additional_compensations is None:
            from .payroll_additional_compensations.client import PayrollAdditionalCompensationsClient

            self._payroll_additional_compensations = PayrollAdditionalCompensationsClient(
                client_wrapper=self._client_wrapper
            )
        return self._payroll_additional_compensations

    @property
    def payroll_taxonomies(self):
        if self._payroll_taxonomies is None:
            from .payroll_taxonomies.client import PayrollTaxonomiesClient

            self._payroll_taxonomies = PayrollTaxonomiesClient(client_wrapper=self._client_wrapper)
        return self._payroll_taxonomies

    @property
    def core_workplaces_v2(self):
        if self._core_workplaces_v2 is None:
            from .core_workplaces_v2.client import CoreWorkplacesV2Client

            self._core_workplaces_v2 = CoreWorkplacesV2Client(client_wrapper=self._client_wrapper)
        return self._core_workplaces_v2

    @property
    def custom_fields_v2(self):
        if self._custom_fields_v2 is None:
            from .custom_fields_v2.client import CustomFieldsV2Client

            self._custom_fields_v2 = CustomFieldsV2Client(client_wrapper=self._client_wrapper)
        return self._custom_fields_v2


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



    api_key : str
    token : typing.Union[str, typing.Callable[[], str]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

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

    client = AsyncFernApi(
        api_key="YOUR_API_KEY",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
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
            api_key=api_key,
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._core_employees_v1: typing.Optional[AsyncCoreEmployeesV1Client] = None
        self._core_employees_v2: typing.Optional[AsyncCoreEmployeesV2Client] = None
        self._core_webhooks_v2: typing.Optional[AsyncCoreWebhooksV2Client] = None
        self._core_me: typing.Optional[AsyncCoreMeClient] = None
        self._core_locations: typing.Optional[AsyncCoreLocationsClient] = None
        self._core_holidays: typing.Optional[AsyncCoreHolidaysClient] = None
        self._core_teams: typing.Optional[AsyncCoreTeamsClient] = None
        self._core_files_folders: typing.Optional[AsyncCoreFilesFoldersClient] = None
        self._core_files_documents: typing.Optional[AsyncCoreFilesDocumentsClient] = None
        self._core_legal_entities: typing.Optional[AsyncCoreLegalEntitiesClient] = None
        self._core_keys: typing.Optional[AsyncCoreKeysClient] = None
        self._core_tasks: typing.Optional[AsyncCoreTasksClient] = None
        self._time_attendance_v1: typing.Optional[AsyncTimeAttendanceV1Client] = None
        self._time_attendance_v2: typing.Optional[AsyncTimeAttendanceV2Client] = None
        self._time_leave_types: typing.Optional[AsyncTimeLeaveTypesClient] = None
        self._time_leaves_v1: typing.Optional[AsyncTimeLeavesV1Client] = None
        self._time_leaves_v2: typing.Optional[AsyncTimeLeavesV2Client] = None
        self._payroll_family_situations: typing.Optional[AsyncPayrollFamilySituationsClient] = None
        self._core_custom_fields: typing.Optional[AsyncCoreCustomFieldsClient] = None
        self._core_posts: typing.Optional[AsyncCorePostsClient] = None
        self._ats_job_postings: typing.Optional[AsyncAtsJobPostingsClient] = None
        self._ats_candidates: typing.Optional[AsyncAtsCandidatesClient] = None
        self._payroll_contracts: typing.Optional[AsyncPayrollContractsClient] = None
        self._payroll_supplements: typing.Optional[AsyncPayrollSupplementsClient] = None
        self._payroll_integrations_codes: typing.Optional[AsyncPayrollIntegrationsCodesClient] = None
        self._time_shift_management: typing.Optional[AsyncTimeShiftManagementClient] = None
        self._time_breaks: typing.Optional[AsyncTimeBreaksClient] = None
        self._time_breaks_configurations_for_dates: typing.Optional[AsyncTimeBreaksConfigurationsForDatesClient] = None
        self._ats_applications: typing.Optional[AsyncAtsApplicationsClient] = None
        self._ats_messages: typing.Optional[AsyncAtsMessagesClient] = None
        self._core_bulk: typing.Optional[AsyncCoreBulkClient] = None
        self._core_custom_tables: typing.Optional[AsyncCoreCustomTablesClient] = None
        self._core_events: typing.Optional[AsyncCoreEventsClient] = None
        self._core_webhooks: typing.Optional[AsyncCoreWebhooksClient] = None
        self._time_timeoff_policies: typing.Optional[AsyncTimeTimeoffPoliciesClient] = None
        self._finance_expenses: typing.Optional[AsyncFinanceExpensesClient] = None
        self._payroll_additional_compensations: typing.Optional[AsyncPayrollAdditionalCompensationsClient] = None
        self._payroll_taxonomies: typing.Optional[AsyncPayrollTaxonomiesClient] = None
        self._core_workplaces_v2: typing.Optional[AsyncCoreWorkplacesV2Client] = None
        self._custom_fields_v2: typing.Optional[AsyncCustomFieldsV2Client] = None

    @property
    def core_employees_v1(self):
        if self._core_employees_v1 is None:
            from .core_employees_v1.client import AsyncCoreEmployeesV1Client

            self._core_employees_v1 = AsyncCoreEmployeesV1Client(client_wrapper=self._client_wrapper)
        return self._core_employees_v1

    @property
    def core_employees_v2(self):
        if self._core_employees_v2 is None:
            from .core_employees_v2.client import AsyncCoreEmployeesV2Client

            self._core_employees_v2 = AsyncCoreEmployeesV2Client(client_wrapper=self._client_wrapper)
        return self._core_employees_v2

    @property
    def core_webhooks_v2(self):
        if self._core_webhooks_v2 is None:
            from .core_webhooks_v2.client import AsyncCoreWebhooksV2Client

            self._core_webhooks_v2 = AsyncCoreWebhooksV2Client(client_wrapper=self._client_wrapper)
        return self._core_webhooks_v2

    @property
    def core_me(self):
        if self._core_me is None:
            from .core_me.client import AsyncCoreMeClient

            self._core_me = AsyncCoreMeClient(client_wrapper=self._client_wrapper)
        return self._core_me

    @property
    def core_locations(self):
        if self._core_locations is None:
            from .core_locations.client import AsyncCoreLocationsClient

            self._core_locations = AsyncCoreLocationsClient(client_wrapper=self._client_wrapper)
        return self._core_locations

    @property
    def core_holidays(self):
        if self._core_holidays is None:
            from .core_holidays.client import AsyncCoreHolidaysClient

            self._core_holidays = AsyncCoreHolidaysClient(client_wrapper=self._client_wrapper)
        return self._core_holidays

    @property
    def core_teams(self):
        if self._core_teams is None:
            from .core_teams.client import AsyncCoreTeamsClient

            self._core_teams = AsyncCoreTeamsClient(client_wrapper=self._client_wrapper)
        return self._core_teams

    @property
    def core_files_folders(self):
        if self._core_files_folders is None:
            from .core_files_folders.client import AsyncCoreFilesFoldersClient

            self._core_files_folders = AsyncCoreFilesFoldersClient(client_wrapper=self._client_wrapper)
        return self._core_files_folders

    @property
    def core_files_documents(self):
        if self._core_files_documents is None:
            from .core_files_documents.client import AsyncCoreFilesDocumentsClient

            self._core_files_documents = AsyncCoreFilesDocumentsClient(client_wrapper=self._client_wrapper)
        return self._core_files_documents

    @property
    def core_legal_entities(self):
        if self._core_legal_entities is None:
            from .core_legal_entities.client import AsyncCoreLegalEntitiesClient

            self._core_legal_entities = AsyncCoreLegalEntitiesClient(client_wrapper=self._client_wrapper)
        return self._core_legal_entities

    @property
    def core_keys(self):
        if self._core_keys is None:
            from .core_keys.client import AsyncCoreKeysClient

            self._core_keys = AsyncCoreKeysClient(client_wrapper=self._client_wrapper)
        return self._core_keys

    @property
    def core_tasks(self):
        if self._core_tasks is None:
            from .core_tasks.client import AsyncCoreTasksClient

            self._core_tasks = AsyncCoreTasksClient(client_wrapper=self._client_wrapper)
        return self._core_tasks

    @property
    def time_attendance_v1(self):
        if self._time_attendance_v1 is None:
            from .time_attendance_v1.client import AsyncTimeAttendanceV1Client

            self._time_attendance_v1 = AsyncTimeAttendanceV1Client(client_wrapper=self._client_wrapper)
        return self._time_attendance_v1

    @property
    def time_attendance_v2(self):
        if self._time_attendance_v2 is None:
            from .time_attendance_v2.client import AsyncTimeAttendanceV2Client

            self._time_attendance_v2 = AsyncTimeAttendanceV2Client(client_wrapper=self._client_wrapper)
        return self._time_attendance_v2

    @property
    def time_leave_types(self):
        if self._time_leave_types is None:
            from .time_leave_types.client import AsyncTimeLeaveTypesClient

            self._time_leave_types = AsyncTimeLeaveTypesClient(client_wrapper=self._client_wrapper)
        return self._time_leave_types

    @property
    def time_leaves_v1(self):
        if self._time_leaves_v1 is None:
            from .time_leaves_v1.client import AsyncTimeLeavesV1Client

            self._time_leaves_v1 = AsyncTimeLeavesV1Client(client_wrapper=self._client_wrapper)
        return self._time_leaves_v1

    @property
    def time_leaves_v2(self):
        if self._time_leaves_v2 is None:
            from .time_leaves_v2.client import AsyncTimeLeavesV2Client

            self._time_leaves_v2 = AsyncTimeLeavesV2Client(client_wrapper=self._client_wrapper)
        return self._time_leaves_v2

    @property
    def payroll_family_situations(self):
        if self._payroll_family_situations is None:
            from .payroll_family_situations.client import AsyncPayrollFamilySituationsClient

            self._payroll_family_situations = AsyncPayrollFamilySituationsClient(client_wrapper=self._client_wrapper)
        return self._payroll_family_situations

    @property
    def core_custom_fields(self):
        if self._core_custom_fields is None:
            from .core_custom_fields.client import AsyncCoreCustomFieldsClient

            self._core_custom_fields = AsyncCoreCustomFieldsClient(client_wrapper=self._client_wrapper)
        return self._core_custom_fields

    @property
    def core_posts(self):
        if self._core_posts is None:
            from .core_posts.client import AsyncCorePostsClient

            self._core_posts = AsyncCorePostsClient(client_wrapper=self._client_wrapper)
        return self._core_posts

    @property
    def ats_job_postings(self):
        if self._ats_job_postings is None:
            from .ats_job_postings.client import AsyncAtsJobPostingsClient

            self._ats_job_postings = AsyncAtsJobPostingsClient(client_wrapper=self._client_wrapper)
        return self._ats_job_postings

    @property
    def ats_candidates(self):
        if self._ats_candidates is None:
            from .ats_candidates.client import AsyncAtsCandidatesClient

            self._ats_candidates = AsyncAtsCandidatesClient(client_wrapper=self._client_wrapper)
        return self._ats_candidates

    @property
    def payroll_contracts(self):
        if self._payroll_contracts is None:
            from .payroll_contracts.client import AsyncPayrollContractsClient

            self._payroll_contracts = AsyncPayrollContractsClient(client_wrapper=self._client_wrapper)
        return self._payroll_contracts

    @property
    def payroll_supplements(self):
        if self._payroll_supplements is None:
            from .payroll_supplements.client import AsyncPayrollSupplementsClient

            self._payroll_supplements = AsyncPayrollSupplementsClient(client_wrapper=self._client_wrapper)
        return self._payroll_supplements

    @property
    def payroll_integrations_codes(self):
        if self._payroll_integrations_codes is None:
            from .payroll_integrations_codes.client import AsyncPayrollIntegrationsCodesClient

            self._payroll_integrations_codes = AsyncPayrollIntegrationsCodesClient(client_wrapper=self._client_wrapper)
        return self._payroll_integrations_codes

    @property
    def time_shift_management(self):
        if self._time_shift_management is None:
            from .time_shift_management.client import AsyncTimeShiftManagementClient

            self._time_shift_management = AsyncTimeShiftManagementClient(client_wrapper=self._client_wrapper)
        return self._time_shift_management

    @property
    def time_breaks(self):
        if self._time_breaks is None:
            from .time_breaks.client import AsyncTimeBreaksClient

            self._time_breaks = AsyncTimeBreaksClient(client_wrapper=self._client_wrapper)
        return self._time_breaks

    @property
    def time_breaks_configurations_for_dates(self):
        if self._time_breaks_configurations_for_dates is None:
            from .time_breaks_configurations_for_dates.client import (
                AsyncTimeBreaksConfigurationsForDatesClient,
            )

            self._time_breaks_configurations_for_dates = AsyncTimeBreaksConfigurationsForDatesClient(
                client_wrapper=self._client_wrapper
            )
        return self._time_breaks_configurations_for_dates

    @property
    def ats_applications(self):
        if self._ats_applications is None:
            from .ats_applications.client import AsyncAtsApplicationsClient

            self._ats_applications = AsyncAtsApplicationsClient(client_wrapper=self._client_wrapper)
        return self._ats_applications

    @property
    def ats_messages(self):
        if self._ats_messages is None:
            from .ats_messages.client import AsyncAtsMessagesClient

            self._ats_messages = AsyncAtsMessagesClient(client_wrapper=self._client_wrapper)
        return self._ats_messages

    @property
    def core_bulk(self):
        if self._core_bulk is None:
            from .core_bulk.client import AsyncCoreBulkClient

            self._core_bulk = AsyncCoreBulkClient(client_wrapper=self._client_wrapper)
        return self._core_bulk

    @property
    def core_custom_tables(self):
        if self._core_custom_tables is None:
            from .core_custom_tables.client import AsyncCoreCustomTablesClient

            self._core_custom_tables = AsyncCoreCustomTablesClient(client_wrapper=self._client_wrapper)
        return self._core_custom_tables

    @property
    def core_events(self):
        if self._core_events is None:
            from .core_events.client import AsyncCoreEventsClient

            self._core_events = AsyncCoreEventsClient(client_wrapper=self._client_wrapper)
        return self._core_events

    @property
    def core_webhooks(self):
        if self._core_webhooks is None:
            from .core_webhooks.client import AsyncCoreWebhooksClient

            self._core_webhooks = AsyncCoreWebhooksClient(client_wrapper=self._client_wrapper)
        return self._core_webhooks

    @property
    def time_timeoff_policies(self):
        if self._time_timeoff_policies is None:
            from .time_timeoff_policies.client import AsyncTimeTimeoffPoliciesClient

            self._time_timeoff_policies = AsyncTimeTimeoffPoliciesClient(client_wrapper=self._client_wrapper)
        return self._time_timeoff_policies

    @property
    def finance_expenses(self):
        if self._finance_expenses is None:
            from .finance_expenses.client import AsyncFinanceExpensesClient

            self._finance_expenses = AsyncFinanceExpensesClient(client_wrapper=self._client_wrapper)
        return self._finance_expenses

    @property
    def payroll_additional_compensations(self):
        if self._payroll_additional_compensations is None:
            from .payroll_additional_compensations.client import AsyncPayrollAdditionalCompensationsClient

            self._payroll_additional_compensations = AsyncPayrollAdditionalCompensationsClient(
                client_wrapper=self._client_wrapper
            )
        return self._payroll_additional_compensations

    @property
    def payroll_taxonomies(self):
        if self._payroll_taxonomies is None:
            from .payroll_taxonomies.client import AsyncPayrollTaxonomiesClient

            self._payroll_taxonomies = AsyncPayrollTaxonomiesClient(client_wrapper=self._client_wrapper)
        return self._payroll_taxonomies

    @property
    def core_workplaces_v2(self):
        if self._core_workplaces_v2 is None:
            from .core_workplaces_v2.client import AsyncCoreWorkplacesV2Client

            self._core_workplaces_v2 = AsyncCoreWorkplacesV2Client(client_wrapper=self._client_wrapper)
        return self._core_workplaces_v2

    @property
    def custom_fields_v2(self):
        if self._custom_fields_v2 is None:
            from .custom_fields_v2.client import AsyncCustomFieldsV2Client

            self._custom_fields_v2 = AsyncCustomFieldsV2Client(client_wrapper=self._client_wrapper)
        return self._custom_fields_v2


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
