

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .dashboard_controller.client import AsyncDashboardControllerClient, DashboardControllerClient
    from .image_controller.client import AsyncImageControllerClient, ImageControllerClient
    from .tb_resource_controller.client import AsyncTbResourceControllerClient, TbResourceControllerClient
    from .ui_settings_controller.client import AsyncUiSettingsControllerClient, UiSettingsControllerClient
    from .widget_type_controller.client import AsyncWidgetTypeControllerClient, WidgetTypeControllerClient
    from .widgets_bundle_controller.client import AsyncWidgetsBundleControllerClient, WidgetsBundleControllerClient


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
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
        self._tb_resource_controller: typing.Optional[TbResourceControllerClient] = None
        self._image_controller: typing.Optional[ImageControllerClient] = None
        self._widgets_bundle_controller: typing.Optional[WidgetsBundleControllerClient] = None
        self._widget_type_controller: typing.Optional[WidgetTypeControllerClient] = None
        self._dashboard_controller: typing.Optional[DashboardControllerClient] = None
        self._ui_settings_controller: typing.Optional[UiSettingsControllerClient] = None

    @property
    def tb_resource_controller(self):
        if self._tb_resource_controller is None:
            from .tb_resource_controller.client import TbResourceControllerClient

            self._tb_resource_controller = TbResourceControllerClient(client_wrapper=self._client_wrapper)
        return self._tb_resource_controller

    @property
    def image_controller(self):
        if self._image_controller is None:
            from .image_controller.client import ImageControllerClient

            self._image_controller = ImageControllerClient(client_wrapper=self._client_wrapper)
        return self._image_controller

    @property
    def widgets_bundle_controller(self):
        if self._widgets_bundle_controller is None:
            from .widgets_bundle_controller.client import WidgetsBundleControllerClient

            self._widgets_bundle_controller = WidgetsBundleControllerClient(client_wrapper=self._client_wrapper)
        return self._widgets_bundle_controller

    @property
    def widget_type_controller(self):
        if self._widget_type_controller is None:
            from .widget_type_controller.client import WidgetTypeControllerClient

            self._widget_type_controller = WidgetTypeControllerClient(client_wrapper=self._client_wrapper)
        return self._widget_type_controller

    @property
    def dashboard_controller(self):
        if self._dashboard_controller is None:
            from .dashboard_controller.client import DashboardControllerClient

            self._dashboard_controller = DashboardControllerClient(client_wrapper=self._client_wrapper)
        return self._dashboard_controller

    @property
    def ui_settings_controller(self):
        if self._ui_settings_controller is None:
            from .ui_settings_controller.client import UiSettingsControllerClient

            self._ui_settings_controller = UiSettingsControllerClient(client_wrapper=self._client_wrapper)
        return self._ui_settings_controller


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

    client = AsyncFernApi(
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
            api_key=api_key,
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
        self._tb_resource_controller: typing.Optional[AsyncTbResourceControllerClient] = None
        self._image_controller: typing.Optional[AsyncImageControllerClient] = None
        self._widgets_bundle_controller: typing.Optional[AsyncWidgetsBundleControllerClient] = None
        self._widget_type_controller: typing.Optional[AsyncWidgetTypeControllerClient] = None
        self._dashboard_controller: typing.Optional[AsyncDashboardControllerClient] = None
        self._ui_settings_controller: typing.Optional[AsyncUiSettingsControllerClient] = None

    @property
    def tb_resource_controller(self):
        if self._tb_resource_controller is None:
            from .tb_resource_controller.client import AsyncTbResourceControllerClient

            self._tb_resource_controller = AsyncTbResourceControllerClient(client_wrapper=self._client_wrapper)
        return self._tb_resource_controller

    @property
    def image_controller(self):
        if self._image_controller is None:
            from .image_controller.client import AsyncImageControllerClient

            self._image_controller = AsyncImageControllerClient(client_wrapper=self._client_wrapper)
        return self._image_controller

    @property
    def widgets_bundle_controller(self):
        if self._widgets_bundle_controller is None:
            from .widgets_bundle_controller.client import AsyncWidgetsBundleControllerClient

            self._widgets_bundle_controller = AsyncWidgetsBundleControllerClient(client_wrapper=self._client_wrapper)
        return self._widgets_bundle_controller

    @property
    def widget_type_controller(self):
        if self._widget_type_controller is None:
            from .widget_type_controller.client import AsyncWidgetTypeControllerClient

            self._widget_type_controller = AsyncWidgetTypeControllerClient(client_wrapper=self._client_wrapper)
        return self._widget_type_controller

    @property
    def dashboard_controller(self):
        if self._dashboard_controller is None:
            from .dashboard_controller.client import AsyncDashboardControllerClient

            self._dashboard_controller = AsyncDashboardControllerClient(client_wrapper=self._client_wrapper)
        return self._dashboard_controller

    @property
    def ui_settings_controller(self):
        if self._ui_settings_controller is None:
            from .ui_settings_controller.client import AsyncUiSettingsControllerClient

            self._ui_settings_controller = AsyncUiSettingsControllerClient(client_wrapper=self._client_wrapper)
        return self._ui_settings_controller


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
