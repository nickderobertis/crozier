

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .attendance.client import AsyncAttendanceClient, AttendanceClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .charts.client import AsyncChartsClient, ChartsClient
    from .company.client import AsyncCompanyClient, CompanyClient
    from .company_assets.client import AsyncCompanyAssetsClient, CompanyAssetsClient
    from .demo_mode.client import AsyncDemoModeClient, DemoModeClient
    from .directory.client import AsyncDirectoryClient, DirectoryClient
    from .documents.client import AsyncDocumentsClient, DocumentsClient
    from .employees.client import AsyncEmployeesClient, EmployeesClient
    from .expenses.client import AsyncExpensesClient, ExpensesClient
    from .insights.client import AsyncInsightsClient, InsightsClient
    from .learn.client import AsyncLearnClient, LearnClient
    from .leave.client import AsyncLeaveClient, LeaveClient
    from .meta.client import AsyncMetaClient, MetaClient
    from .payroll.client import AsyncPayrollClient, PayrollClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .recruitment.client import AsyncRecruitmentClient, RecruitmentClient
    from .reports.client import AsyncReportsClient, ReportsClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .tasks.client import AsyncTasksClient, TasksClient
    from .teams.client import AsyncTeamsClient, TeamsClient
    from .timesheets.client import AsyncTimesheetsClient, TimesheetsClient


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



    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

    host : typing.Optional[str]
        Server URL variable for 'host'. Defaults to 'localhost'.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        protocol: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
        if protocol is not None or host is not None:
            _protocol = protocol if protocol is not None else "https"
            _host = host if host is not None else "localhost"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{host}/api/v1",
            }
            _url_template = _environment_url_templates.get(environment, "{protocol}://{host}/api/v1")
            if base_url is None:
                base_url = _url_template.format(protocol=_protocol, host=_host)
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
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
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._employees: typing.Optional[EmployeesClient] = None
        self._attendance: typing.Optional[AttendanceClient] = None
        self._leave: typing.Optional[LeaveClient] = None
        self._documents: typing.Optional[DocumentsClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._company: typing.Optional[CompanyClient] = None
        self._charts: typing.Optional[ChartsClient] = None
        self._meta: typing.Optional[MetaClient] = None
        self._settings: typing.Optional[SettingsClient] = None
        self._tasks: typing.Optional[TasksClient] = None
        self._directory: typing.Optional[DirectoryClient] = None
        self._teams: typing.Optional[TeamsClient] = None
        self._timesheets: typing.Optional[TimesheetsClient] = None
        self._expenses: typing.Optional[ExpensesClient] = None
        self._company_assets: typing.Optional[CompanyAssetsClient] = None
        self._insights: typing.Optional[InsightsClient] = None
        self._reports: typing.Optional[ReportsClient] = None
        self._payroll: typing.Optional[PayrollClient] = None
        self._learn: typing.Optional[LearnClient] = None
        self._demo_mode: typing.Optional[DemoModeClient] = None
        self._recruitment: typing.Optional[RecruitmentClient] = None

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def employees(self):
        if self._employees is None:
            from .employees.client import EmployeesClient

            self._employees = EmployeesClient(client_wrapper=self._client_wrapper)
        return self._employees

    @property
    def attendance(self):
        if self._attendance is None:
            from .attendance.client import AttendanceClient

            self._attendance = AttendanceClient(client_wrapper=self._client_wrapper)
        return self._attendance

    @property
    def leave(self):
        if self._leave is None:
            from .leave.client import LeaveClient

            self._leave = LeaveClient(client_wrapper=self._client_wrapper)
        return self._leave

    @property
    def documents(self):
        if self._documents is None:
            from .documents.client import DocumentsClient

            self._documents = DocumentsClient(client_wrapper=self._client_wrapper)
        return self._documents

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def company(self):
        if self._company is None:
            from .company.client import CompanyClient

            self._company = CompanyClient(client_wrapper=self._client_wrapper)
        return self._company

    @property
    def charts(self):
        if self._charts is None:
            from .charts.client import ChartsClient

            self._charts = ChartsClient(client_wrapper=self._client_wrapper)
        return self._charts

    @property
    def meta(self):
        if self._meta is None:
            from .meta.client import MetaClient

            self._meta = MetaClient(client_wrapper=self._client_wrapper)
        return self._meta

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import TasksClient

            self._tasks = TasksClient(client_wrapper=self._client_wrapper)
        return self._tasks

    @property
    def directory(self):
        if self._directory is None:
            from .directory.client import DirectoryClient

            self._directory = DirectoryClient(client_wrapper=self._client_wrapper)
        return self._directory

    @property
    def teams(self):
        if self._teams is None:
            from .teams.client import TeamsClient

            self._teams = TeamsClient(client_wrapper=self._client_wrapper)
        return self._teams

    @property
    def timesheets(self):
        if self._timesheets is None:
            from .timesheets.client import TimesheetsClient

            self._timesheets = TimesheetsClient(client_wrapper=self._client_wrapper)
        return self._timesheets

    @property
    def expenses(self):
        if self._expenses is None:
            from .expenses.client import ExpensesClient

            self._expenses = ExpensesClient(client_wrapper=self._client_wrapper)
        return self._expenses

    @property
    def company_assets(self):
        if self._company_assets is None:
            from .company_assets.client import CompanyAssetsClient

            self._company_assets = CompanyAssetsClient(client_wrapper=self._client_wrapper)
        return self._company_assets

    @property
    def insights(self):
        if self._insights is None:
            from .insights.client import InsightsClient

            self._insights = InsightsClient(client_wrapper=self._client_wrapper)
        return self._insights

    @property
    def reports(self):
        if self._reports is None:
            from .reports.client import ReportsClient

            self._reports = ReportsClient(client_wrapper=self._client_wrapper)
        return self._reports

    @property
    def payroll(self):
        if self._payroll is None:
            from .payroll.client import PayrollClient

            self._payroll = PayrollClient(client_wrapper=self._client_wrapper)
        return self._payroll

    @property
    def learn(self):
        if self._learn is None:
            from .learn.client import LearnClient

            self._learn = LearnClient(client_wrapper=self._client_wrapper)
        return self._learn

    @property
    def demo_mode(self):
        if self._demo_mode is None:
            from .demo_mode.client import DemoModeClient

            self._demo_mode = DemoModeClient(client_wrapper=self._client_wrapper)
        return self._demo_mode

    @property
    def recruitment(self):
        if self._recruitment is None:
            from .recruitment.client import RecruitmentClient

            self._recruitment = RecruitmentClient(client_wrapper=self._client_wrapper)
        return self._recruitment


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



    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

    host : typing.Optional[str]
        Server URL variable for 'host'. Defaults to 'localhost'.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        protocol: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
        if protocol is not None or host is not None:
            _protocol = protocol if protocol is not None else "https"
            _host = host if host is not None else "localhost"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{host}/api/v1",
            }
            _url_template = _environment_url_templates.get(environment, "{protocol}://{host}/api/v1")
            if base_url is None:
                base_url = _url_template.format(protocol=_protocol, host=_host)
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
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
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._employees: typing.Optional[AsyncEmployeesClient] = None
        self._attendance: typing.Optional[AsyncAttendanceClient] = None
        self._leave: typing.Optional[AsyncLeaveClient] = None
        self._documents: typing.Optional[AsyncDocumentsClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._company: typing.Optional[AsyncCompanyClient] = None
        self._charts: typing.Optional[AsyncChartsClient] = None
        self._meta: typing.Optional[AsyncMetaClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None
        self._tasks: typing.Optional[AsyncTasksClient] = None
        self._directory: typing.Optional[AsyncDirectoryClient] = None
        self._teams: typing.Optional[AsyncTeamsClient] = None
        self._timesheets: typing.Optional[AsyncTimesheetsClient] = None
        self._expenses: typing.Optional[AsyncExpensesClient] = None
        self._company_assets: typing.Optional[AsyncCompanyAssetsClient] = None
        self._insights: typing.Optional[AsyncInsightsClient] = None
        self._reports: typing.Optional[AsyncReportsClient] = None
        self._payroll: typing.Optional[AsyncPayrollClient] = None
        self._learn: typing.Optional[AsyncLearnClient] = None
        self._demo_mode: typing.Optional[AsyncDemoModeClient] = None
        self._recruitment: typing.Optional[AsyncRecruitmentClient] = None

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def employees(self):
        if self._employees is None:
            from .employees.client import AsyncEmployeesClient

            self._employees = AsyncEmployeesClient(client_wrapper=self._client_wrapper)
        return self._employees

    @property
    def attendance(self):
        if self._attendance is None:
            from .attendance.client import AsyncAttendanceClient

            self._attendance = AsyncAttendanceClient(client_wrapper=self._client_wrapper)
        return self._attendance

    @property
    def leave(self):
        if self._leave is None:
            from .leave.client import AsyncLeaveClient

            self._leave = AsyncLeaveClient(client_wrapper=self._client_wrapper)
        return self._leave

    @property
    def documents(self):
        if self._documents is None:
            from .documents.client import AsyncDocumentsClient

            self._documents = AsyncDocumentsClient(client_wrapper=self._client_wrapper)
        return self._documents

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def company(self):
        if self._company is None:
            from .company.client import AsyncCompanyClient

            self._company = AsyncCompanyClient(client_wrapper=self._client_wrapper)
        return self._company

    @property
    def charts(self):
        if self._charts is None:
            from .charts.client import AsyncChartsClient

            self._charts = AsyncChartsClient(client_wrapper=self._client_wrapper)
        return self._charts

    @property
    def meta(self):
        if self._meta is None:
            from .meta.client import AsyncMetaClient

            self._meta = AsyncMetaClient(client_wrapper=self._client_wrapper)
        return self._meta

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def tasks(self):
        if self._tasks is None:
            from .tasks.client import AsyncTasksClient

            self._tasks = AsyncTasksClient(client_wrapper=self._client_wrapper)
        return self._tasks

    @property
    def directory(self):
        if self._directory is None:
            from .directory.client import AsyncDirectoryClient

            self._directory = AsyncDirectoryClient(client_wrapper=self._client_wrapper)
        return self._directory

    @property
    def teams(self):
        if self._teams is None:
            from .teams.client import AsyncTeamsClient

            self._teams = AsyncTeamsClient(client_wrapper=self._client_wrapper)
        return self._teams

    @property
    def timesheets(self):
        if self._timesheets is None:
            from .timesheets.client import AsyncTimesheetsClient

            self._timesheets = AsyncTimesheetsClient(client_wrapper=self._client_wrapper)
        return self._timesheets

    @property
    def expenses(self):
        if self._expenses is None:
            from .expenses.client import AsyncExpensesClient

            self._expenses = AsyncExpensesClient(client_wrapper=self._client_wrapper)
        return self._expenses

    @property
    def company_assets(self):
        if self._company_assets is None:
            from .company_assets.client import AsyncCompanyAssetsClient

            self._company_assets = AsyncCompanyAssetsClient(client_wrapper=self._client_wrapper)
        return self._company_assets

    @property
    def insights(self):
        if self._insights is None:
            from .insights.client import AsyncInsightsClient

            self._insights = AsyncInsightsClient(client_wrapper=self._client_wrapper)
        return self._insights

    @property
    def reports(self):
        if self._reports is None:
            from .reports.client import AsyncReportsClient

            self._reports = AsyncReportsClient(client_wrapper=self._client_wrapper)
        return self._reports

    @property
    def payroll(self):
        if self._payroll is None:
            from .payroll.client import AsyncPayrollClient

            self._payroll = AsyncPayrollClient(client_wrapper=self._client_wrapper)
        return self._payroll

    @property
    def learn(self):
        if self._learn is None:
            from .learn.client import AsyncLearnClient

            self._learn = AsyncLearnClient(client_wrapper=self._client_wrapper)
        return self._learn

    @property
    def demo_mode(self):
        if self._demo_mode is None:
            from .demo_mode.client import AsyncDemoModeClient

            self._demo_mode = AsyncDemoModeClient(client_wrapper=self._client_wrapper)
        return self._demo_mode

    @property
    def recruitment(self):
        if self._recruitment is None:
            from .recruitment.client import AsyncRecruitmentClient

            self._recruitment = AsyncRecruitmentClient(client_wrapper=self._client_wrapper)
        return self._recruitment


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
