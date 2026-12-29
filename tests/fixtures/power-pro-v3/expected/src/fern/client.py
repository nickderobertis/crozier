

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .cycles.client import AsyncCyclesClient, CyclesClient
    from .daily_lookups.client import AsyncDailyLookupsClient, DailyLookupsClient
    from .days.client import AsyncDaysClient, DaysClient
    from .enrollment.client import AsyncEnrollmentClient, EnrollmentClient
    from .enrollment_state.client import AsyncEnrollmentStateClient, EnrollmentStateClient
    from .health.client import AsyncHealthClient, HealthClient
    from .lift_maxes.client import AsyncLiftMaxesClient, LiftMaxesClient
    from .lifts.client import AsyncLiftsClient, LiftsClient
    from .manual_progression.client import AsyncManualProgressionClient, ManualProgressionClient
    from .prescriptions.client import AsyncPrescriptionsClient, PrescriptionsClient
    from .program_progressions.client import AsyncProgramProgressionsClient, ProgramProgressionsClient
    from .programs.client import AsyncProgramsClient, ProgramsClient
    from .progression_history.client import AsyncProgressionHistoryClient, ProgressionHistoryClient
    from .progressions.client import AsyncProgressionsClient, ProgressionsClient
    from .state_advancement.client import AsyncStateAdvancementClient, StateAdvancementClient
    from .weekly_lookups.client import AsyncWeeklyLookupsClient, WeeklyLookupsClient
    from .weeks.client import AsyncWeeksClient, WeeksClient
    from .workout_sessions.client import AsyncWorkoutSessionsClient, WorkoutSessionsClient
    from .workouts.client import AsyncWorkoutsClient, WorkoutsClient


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



    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '8080'.

    user_id : str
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
        user_id="YOUR_USER_ID",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        port: typing.Optional[str] = None,
        user_id: str,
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
        if port is not None:
            _port = port if port is not None else "8080"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://localhost:{port}",
            }
            _url_template = _environment_url_templates.get(environment, "http://localhost:{port}")
            if base_url is None:
                base_url = _url_template.format(port=_port)
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            user_id=user_id,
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
        self._health: typing.Optional[HealthClient] = None
        self._lifts: typing.Optional[LiftsClient] = None
        self._lift_maxes: typing.Optional[LiftMaxesClient] = None
        self._prescriptions: typing.Optional[PrescriptionsClient] = None
        self._days: typing.Optional[DaysClient] = None
        self._weeks: typing.Optional[WeeksClient] = None
        self._cycles: typing.Optional[CyclesClient] = None
        self._weekly_lookups: typing.Optional[WeeklyLookupsClient] = None
        self._daily_lookups: typing.Optional[DailyLookupsClient] = None
        self._programs: typing.Optional[ProgramsClient] = None
        self._progressions: typing.Optional[ProgressionsClient] = None
        self._program_progressions: typing.Optional[ProgramProgressionsClient] = None
        self._enrollment: typing.Optional[EnrollmentClient] = None
        self._state_advancement: typing.Optional[StateAdvancementClient] = None
        self._enrollment_state: typing.Optional[EnrollmentStateClient] = None
        self._workout_sessions: typing.Optional[WorkoutSessionsClient] = None
        self._workouts: typing.Optional[WorkoutsClient] = None
        self._progression_history: typing.Optional[ProgressionHistoryClient] = None
        self._manual_progression: typing.Optional[ManualProgressionClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def lifts(self):
        if self._lifts is None:
            from .lifts.client import LiftsClient

            self._lifts = LiftsClient(client_wrapper=self._client_wrapper)
        return self._lifts

    @property
    def lift_maxes(self):
        if self._lift_maxes is None:
            from .lift_maxes.client import LiftMaxesClient

            self._lift_maxes = LiftMaxesClient(client_wrapper=self._client_wrapper)
        return self._lift_maxes

    @property
    def prescriptions(self):
        if self._prescriptions is None:
            from .prescriptions.client import PrescriptionsClient

            self._prescriptions = PrescriptionsClient(client_wrapper=self._client_wrapper)
        return self._prescriptions

    @property
    def days(self):
        if self._days is None:
            from .days.client import DaysClient

            self._days = DaysClient(client_wrapper=self._client_wrapper)
        return self._days

    @property
    def weeks(self):
        if self._weeks is None:
            from .weeks.client import WeeksClient

            self._weeks = WeeksClient(client_wrapper=self._client_wrapper)
        return self._weeks

    @property
    def cycles(self):
        if self._cycles is None:
            from .cycles.client import CyclesClient

            self._cycles = CyclesClient(client_wrapper=self._client_wrapper)
        return self._cycles

    @property
    def weekly_lookups(self):
        if self._weekly_lookups is None:
            from .weekly_lookups.client import WeeklyLookupsClient

            self._weekly_lookups = WeeklyLookupsClient(client_wrapper=self._client_wrapper)
        return self._weekly_lookups

    @property
    def daily_lookups(self):
        if self._daily_lookups is None:
            from .daily_lookups.client import DailyLookupsClient

            self._daily_lookups = DailyLookupsClient(client_wrapper=self._client_wrapper)
        return self._daily_lookups

    @property
    def programs(self):
        if self._programs is None:
            from .programs.client import ProgramsClient

            self._programs = ProgramsClient(client_wrapper=self._client_wrapper)
        return self._programs

    @property
    def progressions(self):
        if self._progressions is None:
            from .progressions.client import ProgressionsClient

            self._progressions = ProgressionsClient(client_wrapper=self._client_wrapper)
        return self._progressions

    @property
    def program_progressions(self):
        if self._program_progressions is None:
            from .program_progressions.client import ProgramProgressionsClient

            self._program_progressions = ProgramProgressionsClient(client_wrapper=self._client_wrapper)
        return self._program_progressions

    @property
    def enrollment(self):
        if self._enrollment is None:
            from .enrollment.client import EnrollmentClient

            self._enrollment = EnrollmentClient(client_wrapper=self._client_wrapper)
        return self._enrollment

    @property
    def state_advancement(self):
        if self._state_advancement is None:
            from .state_advancement.client import StateAdvancementClient

            self._state_advancement = StateAdvancementClient(client_wrapper=self._client_wrapper)
        return self._state_advancement

    @property
    def enrollment_state(self):
        if self._enrollment_state is None:
            from .enrollment_state.client import EnrollmentStateClient

            self._enrollment_state = EnrollmentStateClient(client_wrapper=self._client_wrapper)
        return self._enrollment_state

    @property
    def workout_sessions(self):
        if self._workout_sessions is None:
            from .workout_sessions.client import WorkoutSessionsClient

            self._workout_sessions = WorkoutSessionsClient(client_wrapper=self._client_wrapper)
        return self._workout_sessions

    @property
    def workouts(self):
        if self._workouts is None:
            from .workouts.client import WorkoutsClient

            self._workouts = WorkoutsClient(client_wrapper=self._client_wrapper)
        return self._workouts

    @property
    def progression_history(self):
        if self._progression_history is None:
            from .progression_history.client import ProgressionHistoryClient

            self._progression_history = ProgressionHistoryClient(client_wrapper=self._client_wrapper)
        return self._progression_history

    @property
    def manual_progression(self):
        if self._manual_progression is None:
            from .manual_progression.client import ManualProgressionClient

            self._manual_progression = ManualProgressionClient(client_wrapper=self._client_wrapper)
        return self._manual_progression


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



    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '8080'.

    user_id : str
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
        user_id="YOUR_USER_ID",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        port: typing.Optional[str] = None,
        user_id: str,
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
        if port is not None:
            _port = port if port is not None else "8080"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://localhost:{port}",
            }
            _url_template = _environment_url_templates.get(environment, "http://localhost:{port}")
            if base_url is None:
                base_url = _url_template.format(port=_port)
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            user_id=user_id,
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
        self._health: typing.Optional[AsyncHealthClient] = None
        self._lifts: typing.Optional[AsyncLiftsClient] = None
        self._lift_maxes: typing.Optional[AsyncLiftMaxesClient] = None
        self._prescriptions: typing.Optional[AsyncPrescriptionsClient] = None
        self._days: typing.Optional[AsyncDaysClient] = None
        self._weeks: typing.Optional[AsyncWeeksClient] = None
        self._cycles: typing.Optional[AsyncCyclesClient] = None
        self._weekly_lookups: typing.Optional[AsyncWeeklyLookupsClient] = None
        self._daily_lookups: typing.Optional[AsyncDailyLookupsClient] = None
        self._programs: typing.Optional[AsyncProgramsClient] = None
        self._progressions: typing.Optional[AsyncProgressionsClient] = None
        self._program_progressions: typing.Optional[AsyncProgramProgressionsClient] = None
        self._enrollment: typing.Optional[AsyncEnrollmentClient] = None
        self._state_advancement: typing.Optional[AsyncStateAdvancementClient] = None
        self._enrollment_state: typing.Optional[AsyncEnrollmentStateClient] = None
        self._workout_sessions: typing.Optional[AsyncWorkoutSessionsClient] = None
        self._workouts: typing.Optional[AsyncWorkoutsClient] = None
        self._progression_history: typing.Optional[AsyncProgressionHistoryClient] = None
        self._manual_progression: typing.Optional[AsyncManualProgressionClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def lifts(self):
        if self._lifts is None:
            from .lifts.client import AsyncLiftsClient

            self._lifts = AsyncLiftsClient(client_wrapper=self._client_wrapper)
        return self._lifts

    @property
    def lift_maxes(self):
        if self._lift_maxes is None:
            from .lift_maxes.client import AsyncLiftMaxesClient

            self._lift_maxes = AsyncLiftMaxesClient(client_wrapper=self._client_wrapper)
        return self._lift_maxes

    @property
    def prescriptions(self):
        if self._prescriptions is None:
            from .prescriptions.client import AsyncPrescriptionsClient

            self._prescriptions = AsyncPrescriptionsClient(client_wrapper=self._client_wrapper)
        return self._prescriptions

    @property
    def days(self):
        if self._days is None:
            from .days.client import AsyncDaysClient

            self._days = AsyncDaysClient(client_wrapper=self._client_wrapper)
        return self._days

    @property
    def weeks(self):
        if self._weeks is None:
            from .weeks.client import AsyncWeeksClient

            self._weeks = AsyncWeeksClient(client_wrapper=self._client_wrapper)
        return self._weeks

    @property
    def cycles(self):
        if self._cycles is None:
            from .cycles.client import AsyncCyclesClient

            self._cycles = AsyncCyclesClient(client_wrapper=self._client_wrapper)
        return self._cycles

    @property
    def weekly_lookups(self):
        if self._weekly_lookups is None:
            from .weekly_lookups.client import AsyncWeeklyLookupsClient

            self._weekly_lookups = AsyncWeeklyLookupsClient(client_wrapper=self._client_wrapper)
        return self._weekly_lookups

    @property
    def daily_lookups(self):
        if self._daily_lookups is None:
            from .daily_lookups.client import AsyncDailyLookupsClient

            self._daily_lookups = AsyncDailyLookupsClient(client_wrapper=self._client_wrapper)
        return self._daily_lookups

    @property
    def programs(self):
        if self._programs is None:
            from .programs.client import AsyncProgramsClient

            self._programs = AsyncProgramsClient(client_wrapper=self._client_wrapper)
        return self._programs

    @property
    def progressions(self):
        if self._progressions is None:
            from .progressions.client import AsyncProgressionsClient

            self._progressions = AsyncProgressionsClient(client_wrapper=self._client_wrapper)
        return self._progressions

    @property
    def program_progressions(self):
        if self._program_progressions is None:
            from .program_progressions.client import AsyncProgramProgressionsClient

            self._program_progressions = AsyncProgramProgressionsClient(client_wrapper=self._client_wrapper)
        return self._program_progressions

    @property
    def enrollment(self):
        if self._enrollment is None:
            from .enrollment.client import AsyncEnrollmentClient

            self._enrollment = AsyncEnrollmentClient(client_wrapper=self._client_wrapper)
        return self._enrollment

    @property
    def state_advancement(self):
        if self._state_advancement is None:
            from .state_advancement.client import AsyncStateAdvancementClient

            self._state_advancement = AsyncStateAdvancementClient(client_wrapper=self._client_wrapper)
        return self._state_advancement

    @property
    def enrollment_state(self):
        if self._enrollment_state is None:
            from .enrollment_state.client import AsyncEnrollmentStateClient

            self._enrollment_state = AsyncEnrollmentStateClient(client_wrapper=self._client_wrapper)
        return self._enrollment_state

    @property
    def workout_sessions(self):
        if self._workout_sessions is None:
            from .workout_sessions.client import AsyncWorkoutSessionsClient

            self._workout_sessions = AsyncWorkoutSessionsClient(client_wrapper=self._client_wrapper)
        return self._workout_sessions

    @property
    def workouts(self):
        if self._workouts is None:
            from .workouts.client import AsyncWorkoutsClient

            self._workouts = AsyncWorkoutsClient(client_wrapper=self._client_wrapper)
        return self._workouts

    @property
    def progression_history(self):
        if self._progression_history is None:
            from .progression_history.client import AsyncProgressionHistoryClient

            self._progression_history = AsyncProgressionHistoryClient(client_wrapper=self._client_wrapper)
        return self._progression_history

    @property
    def manual_progression(self):
        if self._manual_progression is None:
            from .manual_progression.client import AsyncManualProgressionClient

            self._manual_progression = AsyncManualProgressionClient(client_wrapper=self._client_wrapper)
        return self._manual_progression


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
