

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.address import Address
from .types.attributes import Attributes
from .types.check_permissions_request_value import CheckPermissionsRequestValue
from .types.create_quote_request_kind import CreateQuoteRequestKind
from .types.deployment import Deployment
from .types.describe_volume_request import DescribeVolumeRequest
from .types.flag_snapshot import FlagSnapshot
from .types.item_ids import ItemIds
from .types.level import Level
from .types.merge_branch_operation_type import MergeBranchOperationType
from .types.pet import Pet
from .types.priority import Priority
from .types.put_flag_overrides_request_value import PutFlagOverridesRequestValue
from .types.raise_volume_request import RaiseVolumeRequest
from .types.refresh_request import RefreshRequest
from .types.resources import Resources
from .types.set_mute_request import SetMuteRequest
from .types.set_status_request_body import SetStatusRequestBody
from .types.set_volume_request import SetVolumeRequest
from .types.try_mute_request import TryMuteRequest
from .types.unit import Unit
from .types.update_pet_request import UpdatePetRequest

if typing.TYPE_CHECKING:
    from .covers.client import AsyncCoversClient, CoversClient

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
        self._covers: typing.Optional[CoversClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def put_flag_overrides(
        self,
        *,
        request: typing.Dict[str, PutFlagOverridesRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, PutFlagOverridesRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, PutFlagOverridesRequestValue

        client = FernApi()
        client.put_flag_overrides(
            request={"dark_mode": PutFlagOverridesRequestValue.OFF},
        )
        """
        _response = self._raw_client.put_flag_overrides(request=request, request_options=request_options)
        return _response.data

    def put_flags(self, *, request: FlagSnapshot, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : FlagSnapshot

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, FlagSnapshotValue

        client = FernApi()
        client.put_flags(
            request={"key": FlagSnapshotValue.ON},
        )
        """
        _response = self._raw_client.put_flags(request=request, request_options=request_options)
        return _response.data

    def check_permissions(
        self,
        *,
        request: typing.Dict[str, CheckPermissionsRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, CheckPermissionsRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import CheckPermissionsRequestValue, FernApi

        client = FernApi()
        client.check_permissions(
            request={
                "key": CheckPermissionsRequestValue(
                    resource="resource",
                )
            },
        )
        """
        _response = self._raw_client.check_permissions(request=request, request_options=request_options)
        return _response.data

    def create_quote(
        self,
        *,
        offer_id: str,
        create_quote_request_kind: CreateQuoteRequestKind,
        module: typing.Optional[str] = OMIT,
        service: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        offer_id : str

        create_quote_request_kind : CreateQuoteRequestKind

        module : typing.Optional[str]

        service : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import CreateQuoteRequestKind, FernApi

        client = FernApi()
        client.create_quote(
            offer_id="offer_id",
            create_quote_request_kind=CreateQuoteRequestKind.SERVICE,
        )
        """
        _response = self._raw_client.create_quote(
            offer_id=offer_id,
            create_quote_request_kind=create_quote_request_kind,
            module=module,
            service=service,
            request_options=request_options,
        )
        return _response.data

    def add_pet(self, *, request: Pet, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Pet

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Pet_Cat

        client = FernApi()
        client.add_pet(
            request=Pet_Cat(
                name="string",
            ),
        )
        """
        _response = self._raw_client.add_pet(request=request, request_options=request_options)
        return _response.data

    def update_pet(self, *, request: UpdatePetRequest, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : UpdatePetRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, UpdatePetRequest_Cat

        client = FernApi()
        client.update_pet(
            request=UpdatePetRequest_Cat(
                name="string",
            ),
        )
        """
        _response = self._raw_client.update_pet(request=request, request_options=request_options)
        return _response.data

    def check_addresses(
        self, *, request: typing.Sequence[Address], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[Address]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import Address, FernApi

        client = FernApi()
        client.check_addresses(
            request=[
                Address(
                    host="first",
                    port=22,
                ),
                Address(
                    host="second",
                    port=2222,
                ),
            ],
        )
        """
        _response = self._raw_client.check_addresses(request=request, request_options=request_options)
        return _response.data

    def post_items(self, *, request: ItemIds, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : ItemIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.post_items(
            request=["5b7d6cbd"],
        )
        """
        _response = self._raw_client.post_items(request=request, request_options=request_options)
        return _response.data

    def put_keys(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_keys(
            request=["ssh-ed25519 AAAA"],
        )
        """
        _response = self._raw_client.put_keys(request=request, request_options=request_options)
        return _response.data

    def put_resources(self, *, request: Resources, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Resources

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Resource

        client = FernApi()
        client.put_resources(
            request={
                "thing:/": Resource(
                    grant="read",
                )
            },
        )
        """
        _response = self._raw_client.put_resources(request=request, request_options=request_options)
        return _response.data

    def put_unit(self, *, request: Unit, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Unit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_unit(
            request="metres",
        )
        """
        _response = self._raw_client.put_unit(request=request, request_options=request_options)
        return _response.data

    def patch_attributes(self, *, request: Attributes, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.patch_attributes(
            request={"maker": "ACME", "smart_mode": None, "screen": {"width": 1920}},
        )
        """
        _response = self._raw_client.patch_attributes(request=request, request_options=request_options)
        return _response.data

    def put_value(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_value(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.put_value(request=request, request_options=request_options)
        return _response.data

    def receive_webhook(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.receive_webhook(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.receive_webhook(request=request, request_options=request_options)
        return _response.data

    def deploy(
        self, *, request: typing.Optional[Deployment] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Deployment:
        """
        Parameters
        ----------
        request : typing.Optional[Deployment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deployment
            Deployed

        Examples
        --------
        from fern import Deployment, FernApi

        client = FernApi()
        client.deploy(
            request=Deployment(),
        )
        """
        _response = self._raw_client.deploy(request=request, request_options=request_options)
        return _response.data

    def refresh(self, *, request: RefreshRequest, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : RefreshRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.refresh(
            request="string",
        )
        """
        _response = self._raw_client.refresh(request=request, request_options=request_options)
        return _response.data

    def save_workspace(
        self, *, payload: str, version: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        payload : str

        version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.save_workspace(
            payload="payload",
            version=1,
        )
        """
        _response = self._raw_client.save_workspace(payload=payload, version=version, request_options=request_options)
        return _response.data

    def run_branch_operation(
        self, *, type: MergeBranchOperationType, target: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : MergeBranchOperationType

        target : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, MergeBranchOperationType

        client = FernApi()
        client.run_branch_operation(
            type=MergeBranchOperationType.MERGE,
            target="target",
        )
        """
        _response = self._raw_client.run_branch_operation(type=type, target=target, request_options=request_options)
        return _response.data

    def raise_level(self, *, request: Level, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Level

        client = FernApi()
        client.raise_level(
            request=Level.HIGH,
        )
        """
        _response = self._raw_client.raise_level(request=request, request_options=request_options)
        return _response.data

    def put_level(self, *, request: Level, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Level

        client = FernApi()
        client.put_level(
            request=Level.LOW,
        )
        """
        _response = self._raw_client.put_level(request=request, request_options=request_options)
        return _response.data

    def put_priority(self, *, request: Priority, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Priority

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.put_priority(
            request=2,
        )
        """
        _response = self._raw_client.put_priority(request=request, request_options=request_options)
        return _response.data

    def set_status(
        self, id: str, *, request: SetStatusRequestBody, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request : SetStatusRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SetStatusRequestBody

        client = FernApi()
        client.set_status(
            id="id",
            request=SetStatusRequestBody.START,
        )
        """
        _response = self._raw_client.set_status(id, request=request, request_options=request_options)
        return _response.data

    def raise_volume(
        self, *, request: RaiseVolumeRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : RaiseVolumeRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, RaiseVolumeRequest

        client = FernApi()
        client.raise_volume(
            request=RaiseVolumeRequest.QUIET,
        )
        """
        _response = self._raw_client.raise_volume(request=request, request_options=request_options)
        return _response.data

    def set_volume(self, *, request: SetVolumeRequest, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : SetVolumeRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SetVolumeRequest

        client = FernApi()
        client.set_volume(
            request=SetVolumeRequest.QUIET,
        )
        """
        _response = self._raw_client.set_volume(request=request, request_options=request_options)
        return _response.data

    def describe_volume(
        self, *, request: DescribeVolumeRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : DescribeVolumeRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import DescribeVolumeRequest, FernApi

        client = FernApi()
        client.describe_volume(
            request=DescribeVolumeRequest.QUIET,
        )
        """
        _response = self._raw_client.describe_volume(request=request, request_options=request_options)
        return _response.data

    def try_mute(self, *, request: TryMuteRequest, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : TryMuteRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, TryMuteRequest

        client = FernApi()
        client.try_mute(
            request=TryMuteRequest.QUIET,
        )
        """
        _response = self._raw_client.try_mute(request=request, request_options=request_options)
        return _response.data

    def set_mute(self, *, request: SetMuteRequest, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : SetMuteRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SetMuteRequest

        client = FernApi()
        client.set_mute(
            request=SetMuteRequest.QUIET,
        )
        """
        _response = self._raw_client.set_mute(request=request, request_options=request_options)
        return _response.data

    @property
    def covers(self):
        if self._covers is None:
            from .covers.client import CoversClient

            self._covers = CoversClient(client_wrapper=self._client_wrapper)
        return self._covers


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
        self._covers: typing.Optional[AsyncCoversClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def put_flag_overrides(
        self,
        *,
        request: typing.Dict[str, PutFlagOverridesRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, PutFlagOverridesRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PutFlagOverridesRequestValue

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_flag_overrides(
                request={"dark_mode": PutFlagOverridesRequestValue.OFF},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_flag_overrides(request=request, request_options=request_options)
        return _response.data

    async def put_flags(
        self, *, request: FlagSnapshot, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : FlagSnapshot

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FlagSnapshotValue

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_flags(
                request={"key": FlagSnapshotValue.ON},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_flags(request=request, request_options=request_options)
        return _response.data

    async def check_permissions(
        self,
        *,
        request: typing.Dict[str, CheckPermissionsRequestValue],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, CheckPermissionsRequestValue]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CheckPermissionsRequestValue

        client = AsyncFernApi()


        async def main() -> None:
            await client.check_permissions(
                request={
                    "key": CheckPermissionsRequestValue(
                        resource="resource",
                    )
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_permissions(request=request, request_options=request_options)
        return _response.data

    async def create_quote(
        self,
        *,
        offer_id: str,
        create_quote_request_kind: CreateQuoteRequestKind,
        module: typing.Optional[str] = OMIT,
        service: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        offer_id : str

        create_quote_request_kind : CreateQuoteRequestKind

        module : typing.Optional[str]

        service : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateQuoteRequestKind

        client = AsyncFernApi()


        async def main() -> None:
            await client.create_quote(
                offer_id="offer_id",
                create_quote_request_kind=CreateQuoteRequestKind.SERVICE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_quote(
            offer_id=offer_id,
            create_quote_request_kind=create_quote_request_kind,
            module=module,
            service=service,
            request_options=request_options,
        )
        return _response.data

    async def add_pet(self, *, request: Pet, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Pet

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Pet_Cat

        client = AsyncFernApi()


        async def main() -> None:
            await client.add_pet(
                request=Pet_Cat(
                    name="string",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_pet(request=request, request_options=request_options)
        return _response.data

    async def update_pet(
        self, *, request: UpdatePetRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : UpdatePetRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UpdatePetRequest_Cat

        client = AsyncFernApi()


        async def main() -> None:
            await client.update_pet(
                request=UpdatePetRequest_Cat(
                    name="string",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_pet(request=request, request_options=request_options)
        return _response.data

    async def check_addresses(
        self, *, request: typing.Sequence[Address], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[Address]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import Address, AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.check_addresses(
                request=[
                    Address(
                        host="first",
                        port=22,
                    ),
                    Address(
                        host="second",
                        port=2222,
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_addresses(request=request, request_options=request_options)
        return _response.data

    async def post_items(self, *, request: ItemIds, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : ItemIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.post_items(
                request=["5b7d6cbd"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_items(request=request, request_options=request_options)
        return _response.data

    async def put_keys(
        self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_keys(
                request=["ssh-ed25519 AAAA"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_keys(request=request, request_options=request_options)
        return _response.data

    async def put_resources(
        self, *, request: Resources, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : Resources

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Resource

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_resources(
                request={
                    "thing:/": Resource(
                        grant="read",
                    )
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_resources(request=request, request_options=request_options)
        return _response.data

    async def put_unit(self, *, request: Unit, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Unit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_unit(
                request="metres",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_unit(request=request, request_options=request_options)
        return _response.data

    async def patch_attributes(
        self, *, request: Attributes, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.patch_attributes(
                request={
                    "maker": "ACME",
                    "smart_mode": None,
                    "screen": {"width": 1920},
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_attributes(request=request, request_options=request_options)
        return _response.data

    async def put_value(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_value(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_value(request=request, request_options=request_options)
        return _response.data

    async def receive_webhook(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.receive_webhook(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.receive_webhook(request=request, request_options=request_options)
        return _response.data

    async def deploy(
        self, *, request: typing.Optional[Deployment] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Deployment:
        """
        Parameters
        ----------
        request : typing.Optional[Deployment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deployment
            Deployed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Deployment

        client = AsyncFernApi()


        async def main() -> None:
            await client.deploy(
                request=Deployment(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deploy(request=request, request_options=request_options)
        return _response.data

    async def refresh(
        self, *, request: RefreshRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : RefreshRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.refresh(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh(request=request, request_options=request_options)
        return _response.data

    async def save_workspace(
        self, *, payload: str, version: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        payload : str

        version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.save_workspace(
                payload="payload",
                version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_workspace(
            payload=payload, version=version, request_options=request_options
        )
        return _response.data

    async def run_branch_operation(
        self, *, type: MergeBranchOperationType, target: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : MergeBranchOperationType

        target : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MergeBranchOperationType

        client = AsyncFernApi()


        async def main() -> None:
            await client.run_branch_operation(
                type=MergeBranchOperationType.MERGE,
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_branch_operation(
            type=type, target=target, request_options=request_options
        )
        return _response.data

    async def raise_level(self, *, request: Level, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Level

        client = AsyncFernApi()


        async def main() -> None:
            await client.raise_level(
                request=Level.HIGH,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.raise_level(request=request, request_options=request_options)
        return _response.data

    async def put_level(self, *, request: Level, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Level

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_level(
                request=Level.LOW,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_level(request=request, request_options=request_options)
        return _response.data

    async def put_priority(self, *, request: Priority, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Priority

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.put_priority(
                request=2,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_priority(request=request, request_options=request_options)
        return _response.data

    async def set_status(
        self, id: str, *, request: SetStatusRequestBody, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request : SetStatusRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SetStatusRequestBody

        client = AsyncFernApi()


        async def main() -> None:
            await client.set_status(
                id="id",
                request=SetStatusRequestBody.START,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_status(id, request=request, request_options=request_options)
        return _response.data

    async def raise_volume(
        self, *, request: RaiseVolumeRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : RaiseVolumeRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RaiseVolumeRequest

        client = AsyncFernApi()


        async def main() -> None:
            await client.raise_volume(
                request=RaiseVolumeRequest.QUIET,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.raise_volume(request=request, request_options=request_options)
        return _response.data

    async def set_volume(
        self, *, request: SetVolumeRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : SetVolumeRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SetVolumeRequest

        client = AsyncFernApi()


        async def main() -> None:
            await client.set_volume(
                request=SetVolumeRequest.QUIET,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_volume(request=request, request_options=request_options)
        return _response.data

    async def describe_volume(
        self, *, request: DescribeVolumeRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : DescribeVolumeRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DescribeVolumeRequest

        client = AsyncFernApi()


        async def main() -> None:
            await client.describe_volume(
                request=DescribeVolumeRequest.QUIET,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.describe_volume(request=request, request_options=request_options)
        return _response.data

    async def try_mute(
        self, *, request: TryMuteRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : TryMuteRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TryMuteRequest

        client = AsyncFernApi()


        async def main() -> None:
            await client.try_mute(
                request=TryMuteRequest.QUIET,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.try_mute(request=request, request_options=request_options)
        return _response.data

    async def set_mute(
        self, *, request: SetMuteRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : SetMuteRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SetMuteRequest

        client = AsyncFernApi()


        async def main() -> None:
            await client.set_mute(
                request=SetMuteRequest.QUIET,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_mute(request=request, request_options=request_options)
        return _response.data

    @property
    def covers(self):
        if self._covers is None:
            from .covers.client import AsyncCoversClient

            self._covers = AsyncCoversClient(client_wrapper=self._client_wrapper)
        return self._covers


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
