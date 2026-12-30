

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.approval_resolve_request_resolution import ApprovalResolveRequestResolution
from .types.approval_result import ApprovalResult
from .types.decision_record import DecisionRecord
from .types.decision_result import DecisionResult
from .types.delegation import Delegation
from .types.evidence_export_result import EvidenceExportResult
from .types.evidence_page_result import EvidencePageResult
from .types.policy_status import PolicyStatus
from .types.status_result import StatusResult
from .types.whoami_result import WhoamiResult


OMIT = typing.cast(typing.Any, ...)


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
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def read_approval(
        self,
        approval_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApprovalResult:
        """
        Parameters
        ----------
        approval_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApprovalResult
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.read_approval(
            approval_ref="approval_ref",
            contract_generation=1,
            scope="scope",
        )
        """
        _response = self._raw_client.read_approval(
            approval_ref, contract_generation=contract_generation, scope=scope, request_options=request_options
        )
        return _response.data

    def resolve_approval(
        self,
        approval_ref_path_param: str,
        *,
        approval_ref: str,
        contract_generation: int,
        resolution: ApprovalResolveRequestResolution,
        scope: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApprovalResult:
        """
        Parameters
        ----------
        approval_ref_path_param : str

        approval_ref : str

        contract_generation : int

        resolution : ApprovalResolveRequestResolution

        scope : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApprovalResult
            Answered

        Examples
        --------
        from fern import ApprovalResolveRequestResolution, FernApi

        client = FernApi()
        client.resolve_approval(
            approval_ref_path_param="approval_ref",
            approval_ref="approval_ref",
            contract_generation=1,
            resolution=ApprovalResolveRequestResolution.APPROVE,
            scope="scope",
        )
        """
        _response = self._raw_client.resolve_approval(
            approval_ref_path_param,
            approval_ref=approval_ref,
            contract_generation=contract_generation,
            resolution=resolution,
            scope=scope,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def ask_decision(
        self,
        *,
        capability: str,
        contract_generation: int,
        accept: typing.Optional[str] = None,
        arguments_digest: typing.Optional[str] = OMIT,
        correlation: typing.Optional[str] = OMIT,
        delegation: typing.Optional[Delegation] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DecisionResult:
        """
        Parameters
        ----------
        capability : str

        contract_generation : int

        accept : typing.Optional[str]

        arguments_digest : typing.Optional[str]

        correlation : typing.Optional[str]

        delegation : typing.Optional[Delegation]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DecisionResult
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.ask_decision(
            capability="capability",
            contract_generation=1,
        )
        """
        _response = self._raw_client.ask_decision(
            capability=capability,
            contract_generation=contract_generation,
            accept=accept,
            arguments_digest=arguments_digest,
            correlation=correlation,
            delegation=delegation,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    def read_decision(
        self,
        decision_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DecisionRecord:
        """
        Parameters
        ----------
        decision_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DecisionRecord
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.read_decision(
            decision_ref="decision_ref",
            contract_generation=1,
            scope="scope",
        )
        """
        _response = self._raw_client.read_decision(
            decision_ref, contract_generation=contract_generation, scope=scope, request_options=request_options
        )
        return _response.data

    def read_policy_status(
        self, *, contract_generation: int, request_options: typing.Optional[RequestOptions] = None
    ) -> PolicyStatus:
        """
        Parameters
        ----------
        contract_generation : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PolicyStatus
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.read_policy_status(
            contract_generation=1,
        )
        """
        _response = self._raw_client.read_policy_status(
            contract_generation=contract_generation, request_options=request_options
        )
        return _response.data

    def read_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvidencePageResult:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvidencePageResult
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.read_evidence(
            scope="scope",
            contract_generation=1,
            from_sequence=1,
        )
        """
        _response = self._raw_client.read_evidence(
            scope,
            contract_generation=contract_generation,
            from_sequence=from_sequence,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def export_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        to_sequence: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvidenceExportResult:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        to_sequence : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvidenceExportResult
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.export_evidence(
            scope="scope",
            contract_generation=1,
            from_sequence=1,
        )
        """
        _response = self._raw_client.export_evidence(
            scope,
            contract_generation=contract_generation,
            from_sequence=from_sequence,
            to_sequence=to_sequence,
            request_options=request_options,
        )
        return _response.data

    def read_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResult
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.read_status()
        """
        _response = self._raw_client.read_status(request_options=request_options)
        return _response.data

    def read_whoami(self, *, request_options: typing.Optional[RequestOptions] = None) -> WhoamiResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoamiResult
            Answered

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.read_whoami()
        """
        _response = self._raw_client.read_whoami(request_options=request_options)
        return _response.data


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
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def read_approval(
        self,
        approval_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApprovalResult:
        """
        Parameters
        ----------
        approval_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApprovalResult
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.read_approval(
                approval_ref="approval_ref",
                contract_generation=1,
                scope="scope",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_approval(
            approval_ref, contract_generation=contract_generation, scope=scope, request_options=request_options
        )
        return _response.data

    async def resolve_approval(
        self,
        approval_ref_path_param: str,
        *,
        approval_ref: str,
        contract_generation: int,
        resolution: ApprovalResolveRequestResolution,
        scope: str,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApprovalResult:
        """
        Parameters
        ----------
        approval_ref_path_param : str

        approval_ref : str

        contract_generation : int

        resolution : ApprovalResolveRequestResolution

        scope : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApprovalResult
            Answered

        Examples
        --------
        import asyncio

        from fern import ApprovalResolveRequestResolution, AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.resolve_approval(
                approval_ref_path_param="approval_ref",
                approval_ref="approval_ref",
                contract_generation=1,
                resolution=ApprovalResolveRequestResolution.APPROVE,
                scope="scope",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resolve_approval(
            approval_ref_path_param,
            approval_ref=approval_ref,
            contract_generation=contract_generation,
            resolution=resolution,
            scope=scope,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def ask_decision(
        self,
        *,
        capability: str,
        contract_generation: int,
        accept: typing.Optional[str] = None,
        arguments_digest: typing.Optional[str] = OMIT,
        correlation: typing.Optional[str] = OMIT,
        delegation: typing.Optional[Delegation] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DecisionResult:
        """
        Parameters
        ----------
        capability : str

        contract_generation : int

        accept : typing.Optional[str]

        arguments_digest : typing.Optional[str]

        correlation : typing.Optional[str]

        delegation : typing.Optional[Delegation]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DecisionResult
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.ask_decision(
                capability="capability",
                contract_generation=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ask_decision(
            capability=capability,
            contract_generation=contract_generation,
            accept=accept,
            arguments_digest=arguments_digest,
            correlation=correlation,
            delegation=delegation,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    async def read_decision(
        self,
        decision_ref: str,
        *,
        contract_generation: int,
        scope: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DecisionRecord:
        """
        Parameters
        ----------
        decision_ref : str

        contract_generation : int

        scope : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DecisionRecord
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.read_decision(
                decision_ref="decision_ref",
                contract_generation=1,
                scope="scope",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_decision(
            decision_ref, contract_generation=contract_generation, scope=scope, request_options=request_options
        )
        return _response.data

    async def read_policy_status(
        self, *, contract_generation: int, request_options: typing.Optional[RequestOptions] = None
    ) -> PolicyStatus:
        """
        Parameters
        ----------
        contract_generation : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PolicyStatus
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.read_policy_status(
                contract_generation=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_policy_status(
            contract_generation=contract_generation, request_options=request_options
        )
        return _response.data

    async def read_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvidencePageResult:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvidencePageResult
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.read_evidence(
                scope="scope",
                contract_generation=1,
                from_sequence=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_evidence(
            scope,
            contract_generation=contract_generation,
            from_sequence=from_sequence,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def export_evidence(
        self,
        scope: str,
        *,
        contract_generation: int,
        from_sequence: int,
        to_sequence: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvidenceExportResult:
        """
        Parameters
        ----------
        scope : str

        contract_generation : int

        from_sequence : int

        to_sequence : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvidenceExportResult
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.export_evidence(
                scope="scope",
                contract_generation=1,
                from_sequence=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_evidence(
            scope,
            contract_generation=contract_generation,
            from_sequence=from_sequence,
            to_sequence=to_sequence,
            request_options=request_options,
        )
        return _response.data

    async def read_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResult
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.read_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_status(request_options=request_options)
        return _response.data

    async def read_whoami(self, *, request_options: typing.Optional[RequestOptions] = None) -> WhoamiResult:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoamiResult
            Answered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.read_whoami()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_whoami(request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
