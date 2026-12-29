

import typing

import httpx
from .http_client import AsyncHttpClient, HttpClient
from .logging import LogConfig, Logger


class BaseClientWrapper:
    def __init__(
        self,
        *,
        o3provider_id: str,
        o3aspsp_id: str,
        o3caller_org_id: str,
        o3caller_client_id: str,
        o3caller_software_statement_id: str,
        o3api_uri: str,
        o3api_operation: str,
        o3consent_id: typing.Optional[str] = None,
        o3caller_interaction_id: typing.Optional[str] = None,
        o3ozone_interaction_id: str,
        o3psu_identifier: typing.Optional[str] = None,
        api_key: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        base_url: str,
        timeout: typing.Optional[float] = None,
        max_retries: int = 2,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        self._o3provider_id = o3provider_id
        self._o3aspsp_id = o3aspsp_id
        self._o3caller_org_id = o3caller_org_id
        self._o3caller_client_id = o3caller_client_id
        self._o3caller_software_statement_id = o3caller_software_statement_id
        self._o3api_uri = o3api_uri
        self._o3api_operation = o3api_operation
        self._o3consent_id = o3consent_id
        self._o3caller_interaction_id = o3caller_interaction_id
        self._o3ozone_interaction_id = o3ozone_interaction_id
        self._o3psu_identifier = o3psu_identifier
        self.api_key = api_key
        self._headers = headers
        self._base_url = base_url
        self._timeout = timeout
        self._max_retries = max_retries
        self._stream_reconnection_enabled = stream_reconnection_enabled
        self._max_stream_reconnection_attempts = max_stream_reconnection_attempts
        self._logging = logging

    def get_headers(self) -> typing.Dict[str, str]:
        import platform

        headers: typing.Dict[str, str] = {
            "X-Fern-Language": "Python",
            "X-Fern-Runtime": f"python/{platform.python_version()}",
            "X-Fern-Platform": f"{platform.system().lower()}/{platform.release()}",
            "X-Fern-SDK-Name": "default-package-name",
            "X-Fern-SDK-Version": "0.0.0",
            **(self.get_custom_headers() or {}),
        }
        headers["o3-provider-id"] = self._o3provider_id
        headers["o3-aspsp-id"] = self._o3aspsp_id
        headers["o3-caller-org-id"] = self._o3caller_org_id
        headers["o3-caller-client-id"] = self._o3caller_client_id
        headers["o3-caller-software-statement-id"] = self._o3caller_software_statement_id
        headers["o3-api-uri"] = self._o3api_uri
        headers["o3-api-operation"] = self._o3api_operation
        if self._o3consent_id is not None:
            headers["o3-consent-id"] = self._o3consent_id
        if self._o3caller_interaction_id is not None:
            headers["o3-caller-interaction-id"] = self._o3caller_interaction_id
        headers["o3-ozone-interaction-id"] = self._o3ozone_interaction_id
        if self._o3psu_identifier is not None:
            headers["o3-psu-identifier"] = self._o3psu_identifier
        headers["Authorization"] = self.api_key
        return headers

    def get_custom_headers(self) -> typing.Optional[typing.Dict[str, str]]:
        return self._headers

    def get_base_url(self) -> str:
        return self._base_url

    def get_timeout(self) -> typing.Optional[float]:
        return self._timeout

    def get_max_retries(self) -> int:
        return self._max_retries

    def get_stream_reconnection_enabled(self) -> bool:
        return self._stream_reconnection_enabled if self._stream_reconnection_enabled is not None else True

    def get_max_stream_reconnection_attempts(self) -> typing.Optional[int]:
        return self._max_stream_reconnection_attempts


class SyncClientWrapper(BaseClientWrapper):
    def __init__(
        self,
        *,
        o3provider_id: str,
        o3aspsp_id: str,
        o3caller_org_id: str,
        o3caller_client_id: str,
        o3caller_software_statement_id: str,
        o3api_uri: str,
        o3api_operation: str,
        o3consent_id: typing.Optional[str] = None,
        o3caller_interaction_id: typing.Optional[str] = None,
        o3ozone_interaction_id: str,
        o3psu_identifier: typing.Optional[str] = None,
        api_key: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        base_url: str,
        timeout: typing.Optional[float] = None,
        max_retries: int = 2,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
        httpx_client: httpx.Client,
    ):
        super().__init__(
            o3provider_id=o3provider_id,
            o3aspsp_id=o3aspsp_id,
            o3caller_org_id=o3caller_org_id,
            o3caller_client_id=o3caller_client_id,
            o3caller_software_statement_id=o3caller_software_statement_id,
            o3api_uri=o3api_uri,
            o3api_operation=o3api_operation,
            o3consent_id=o3consent_id,
            o3caller_interaction_id=o3caller_interaction_id,
            o3ozone_interaction_id=o3ozone_interaction_id,
            o3psu_identifier=o3psu_identifier,
            api_key=api_key,
            headers=headers,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self.httpx_client = HttpClient(
            httpx_client=httpx_client,
            base_headers=self.get_headers,
            base_timeout=self.get_timeout,
            base_url=self.get_base_url,
            base_max_retries=self.get_max_retries(),
            logging_config=self._logging,
        )


class AsyncClientWrapper(BaseClientWrapper):
    def __init__(
        self,
        *,
        o3provider_id: str,
        o3aspsp_id: str,
        o3caller_org_id: str,
        o3caller_client_id: str,
        o3caller_software_statement_id: str,
        o3api_uri: str,
        o3api_operation: str,
        o3consent_id: typing.Optional[str] = None,
        o3caller_interaction_id: typing.Optional[str] = None,
        o3ozone_interaction_id: str,
        o3psu_identifier: typing.Optional[str] = None,
        api_key: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        base_url: str,
        timeout: typing.Optional[float] = None,
        max_retries: int = 2,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        httpx_client: httpx.AsyncClient,
    ):
        super().__init__(
            o3provider_id=o3provider_id,
            o3aspsp_id=o3aspsp_id,
            o3caller_org_id=o3caller_org_id,
            o3caller_client_id=o3caller_client_id,
            o3caller_software_statement_id=o3caller_software_statement_id,
            o3api_uri=o3api_uri,
            o3api_operation=o3api_operation,
            o3consent_id=o3consent_id,
            o3caller_interaction_id=o3caller_interaction_id,
            o3ozone_interaction_id=o3ozone_interaction_id,
            o3psu_identifier=o3psu_identifier,
            api_key=api_key,
            headers=headers,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._async_token = async_token
        self.httpx_client = AsyncHttpClient(
            httpx_client=httpx_client,
            base_headers=self.get_headers,
            base_timeout=self.get_timeout,
            base_url=self.get_base_url,
            base_max_retries=self.get_max_retries(),
            async_base_headers=self.async_get_headers,
            logging_config=self._logging,
        )

    async def async_get_headers(self) -> typing.Dict[str, str]:
        headers = self.get_headers()
        if self._async_token is not None:
            token = await self._async_token()
            headers["Authorization"] = f"Bearer {token}"
        return headers
