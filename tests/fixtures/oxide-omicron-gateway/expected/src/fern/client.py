

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.component_firmware_hash_status import ComponentFirmwareHashStatus
from .types.component_vpd import ComponentVpd
from .types.ena import Ena
from .types.ereporter_restart_uuid import EreporterRestartUuid
from .types.ereports import Ereports
from .types.host_phase2progress import HostPhase2Progress
from .types.host_phase2recovery_image_id import HostPhase2RecoveryImageId
from .types.host_startup_options import HostStartupOptions
from .types.ignition_command import IgnitionCommand
from .types.mupdate_uuid import MupdateUuid
from .types.power_state import PowerState
from .types.rot_cfpa import RotCfpa
from .types.rot_cmpa import RotCmpa
from .types.rot_state import RotState
from .types.sp_component_caboose import SpComponentCaboose
from .types.sp_component_details import SpComponentDetails
from .types.sp_component_firmware_slot import SpComponentFirmwareSlot
from .types.sp_component_list import SpComponentList
from .types.sp_identifier import SpIdentifier
from .types.sp_ignition_info import SpIgnitionInfo
from .types.sp_sensor_reading import SpSensorReading
from .types.sp_state import SpState
from .types.sp_type import SpType
from .types.sp_update_status import SpUpdateStatus
from .types.task_dump import TaskDump


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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

    def ignition_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SpIgnitionInfo]:
        """
        Retreive information for all SPs via the Ignition controller. This is lower latency and has fewer possible failure modes than querying the SP over the management network.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpIgnitionInfo]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ignition_list()
        """
        _response = self._raw_client.ignition_list(request_options=request_options)
        return _response.data

    def ignition_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpIgnitionInfo:
        """
        Retreive information for an SP via the Ignition controller. This is lower latency and has fewer possible failure modes than querying the SP over the management network.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpIgnitionInfo
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ignition_get(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.ignition_get(type, slot, request_options=request_options)
        return _response.data

    def ignition_command(
        self,
        type: SpType,
        slot: int,
        command: IgnitionCommand,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint can be used to transition a target between A2 and A3 (via power-on / power-off) or reset it.

        The management network traffic caused by requests to this endpoint is between this MGS instance and its local ignition controller, _not_ the SP targeted by the command.

        Parameters
        ----------
        type : SpType

        slot : int

        command : IgnitionCommand
            Ignition command to perform on the targeted SP.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, IgnitionCommand, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ignition_command(
            type=SpType.SLED,
            slot=1,
            command=IgnitionCommand.POWER_ON,
        )
        """
        _response = self._raw_client.ignition_command(type, slot, command, request_options=request_options)
        return _response.data

    def sp_all_ids(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SpIdentifier]:
        """
        find and communicate with.

        Note that unlike most MGS endpoints, this endpoint does not send any communication on the management network.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpIdentifier]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_all_ids()
        """
        _response = self._raw_client.sp_all_ids(request_options=request_options)
        return _response.data

    def sp_local_switch_id(self, *, request_options: typing.Optional[RequestOptions] = None) -> SpIdentifier:
        """
        Note that most MGS endpoints behave identically regardless of which scrimlet the MGS instance is running on; this one, however, is intentionally different. This endpoint is _probably_ only useful for clients communicating with MGS over localhost (i.e., other services in the switch zone) who need to know which sidecar they are connected to.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpIdentifier
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_local_switch_id()
        """
        _response = self._raw_client.sp_local_switch_id(request_options=request_options)
        return _response.data

    def recovery_host_phase2upload(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HostPhase2RecoveryImageId:
        """
        host/SP control uart.

        MGS caches this image in memory and is limited to a small, fixed number of images (potentially 1). Uploading a new image may evict the least-recently-requested image if our cache is already full.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostPhase2RecoveryImageId
            successful operation
        """
        _response = self._raw_client.recovery_host_phase2upload(request=request, request_options=request_options)
        return _response.data

    def sp_get(self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None) -> SpState:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpState
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_get(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_get(type, slot, request_options=request_options)
        return _response.data

    def sp_component_list(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpComponentList:
        """
        A component is a distinct entity under an SP's direct control. This lists all those components for a given SP.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpComponentList
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_list(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_component_list(type, slot, request_options=request_options)
        return _response.data

    def sp_component_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SpComponentDetails]:
        """
        This can be useful, for example, to poll the state of a component if another interface has changed the power state of a component or updated a component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpComponentDetails]
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_get(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_get(type, slot, component, request_options=request_options)
        return _response.data

    def sp_component_active_slot_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpComponentFirmwareSlot:
        """
        Note that the meaning of "current" in "currently-active" may vary depending on the component: for example, it may mean "the actively-running slot" or "the slot that will become active the next time the component is booted".

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpComponentFirmwareSlot
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_active_slot_get(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_active_slot_get(
            type, slot, component, request_options=request_options
        )
        return _response.data

    def sp_component_active_slot_set(
        self,
        type: SpType,
        slot_: int,
        component: str,
        *,
        persist: bool,
        slot: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Note that the meaning of "current" in "currently-active" may vary depending on the component: for example, it may mean "the actively-running slot" or "the slot that will become active the next time the component is booted".

        Parameters
        ----------
        type : SpType

        slot_ : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        persist : bool
            Persist this choice of active slot.

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_active_slot_set(
            type=SpType.SLED,
            slot_=1,
            component="component",
            persist=True,
            slot=1,
        )
        """
        _response = self._raw_client.sp_component_active_slot_set(
            type, slot_, component, persist=persist, slot=slot, request_options=request_options
        )
        return _response.data

    def sp_component_caboose_get(
        self,
        type: SpType,
        slot: int,
        component: str,
        *,
        firmware_slot: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpComponentCaboose:
        """
        Not all components have a caboose.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            The firmware slot to for which we want to request caboose information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpComponentCaboose
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_caboose_get(
            type=SpType.SLED,
            slot=1,
            component="component",
            firmware_slot=1,
        )
        """
        _response = self._raw_client.sp_component_caboose_get(
            type, slot, component, firmware_slot=firmware_slot, request_options=request_options
        )
        return _response.data

    def sp_rot_cfpa_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RotCfpa:
        """
        This endpoint is only valid for the `rot` component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RotCfpa
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_rot_cfpa_get(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_rot_cfpa_get(type, slot, component, request_options=request_options)
        return _response.data

    def sp_component_clear_status(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        For components that maintain event counters (e.g., the sidecar `monorail`), this will reset the event counters to zero.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_clear_status(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_clear_status(type, slot, component, request_options=request_options)
        return _response.data

    def sp_rot_cmpa_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RotCmpa:
        """
        This endpoint is only valid for the `rot` component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RotCmpa
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_rot_cmpa_get(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_rot_cmpa_get(type, slot, component, request_options=request_options)
        return _response.data

    def sp_component_hash_firmware_get(
        self,
        type: SpType,
        slot: int,
        component: str,
        firmware_slot: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComponentFirmwareHashStatus:
        """
        This endpoint is only valid for the `host-boot-flash` component.

        Computing the hash takes several seconds; this endpoint returns the current status. If the status is `HashNotStarted`, callers should start hashing using `sp_component_hash_firmware_start()`. If the status is `HashInProgress`, callers should wait a bit then call this endpoint again.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            Firmware slot of the component.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComponentFirmwareHashStatus
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_hash_firmware_get(
            type=SpType.SLED,
            slot=1,
            component="component",
            firmware_slot=1,
        )
        """
        _response = self._raw_client.sp_component_hash_firmware_get(
            type, slot, component, firmware_slot, request_options=request_options
        )
        return _response.data

    def sp_component_hash_firmware_start(
        self,
        type: SpType,
        slot: int,
        component: str,
        firmware_slot: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint is only valid for the `host-boot-flash` component.

        Computing the hash takes several seconds; callers should poll for results using `sp_component_hash_firmware_get()`. In general they should call `sp_component_hash_firmware_get()` first anyway, as the hashes are cached in the SP and may already be ready.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            Firmware slot of the component.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_hash_firmware_start(
            type=SpType.SLED,
            slot=1,
            component="component",
            firmware_slot=1,
        )
        """
        _response = self._raw_client.sp_component_hash_firmware_start(
            type, slot, component, firmware_slot, request_options=request_options
        )
        return _response.data

    def sp_component_reset(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_reset(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_reset(type, slot, component, request_options=request_options)
        return _response.data

    def sp_rot_boot_info(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RotState:
        """
        This endpoint is only valid for the `rot` component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RotState
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_rot_boot_info(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_rot_boot_info(type, slot, component, request_options=request_options)
        return _response.data

    def sp_component_serial_console_attach(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        component's serial console.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_serial_console_attach(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_serial_console_attach(
            type, slot, component, request_options=request_options
        )
        return _response.data

    def sp_component_serial_console_detach(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        serial console, if such a connection exists.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_serial_console_detach(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_serial_console_detach(
            type, slot, component, request_options=request_options
        )
        return _response.data

    def sp_component_update(
        self,
        type: SpType,
        slot: int,
        component: str,
        *,
        firmware_slot: int,
        id: str,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a component of an SP according to its specific update mechanism. This interface is generic for all component types, but resolves to a mechanism specific to the given component type. This may fail for a variety of reasons including the update bundle being invalid or improperly specified or due to an error originating from the SP itself.

        Note that not all components may be updated; components without known update mechanisms will return an error without any inspection of the update bundle.

        Updating the SP itself is done via the component name `sp`.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            The update slot to apply this image to. Supply 0 if the component only has one update slot.

        id : str
            An identifier for this update.

            This ID applies to this single instance of the API call; it is not an ID of `image` itself. Multiple API calls with the same `image` should use different IDs.

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.sp_component_update(
            type, slot, component, firmware_slot=firmware_slot, id=id, request=request, request_options=request_options
        )
        return _response.data

    def sp_component_update_abort(
        self,
        type: SpType,
        slot: int,
        component: str,
        *,
        id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Aborting an update to the SP itself is done via the component name `sp`.

        On a successful return, the update corresponding to the given UUID will no longer be in progress (either aborted or applied).

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        id : str
            The ID of the update to abort.

            If the SP is currently receiving an update with this ID, it will be aborted.

            If the SP is currently receiving an update with a different ID, the abort request will fail.

            If the SP is not currently receiving any update, the request to abort should succeed but will not have actually done anything.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_update_abort(
            type=SpType.SLED,
            slot=1,
            component="component",
            id="id",
        )
        """
        _response = self._raw_client.sp_component_update_abort(
            type, slot, component, id=id, request_options=request_options
        )
        return _response.data

    def sp_component_update_status(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpUpdateStatus:
        """
        Getting the status of an update to the SP itself is done via the component name `sp`.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpUpdateStatus
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_update_status(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_update_status(type, slot, component, request_options=request_options)
        return _response.data

    def sp_component_vpd_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComponentVpd:
        """
        Not all components have VPD. This endpoint will return an error if the requested component does not advertise the `HAS_VPD` DeviceCapability bit.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComponentVpd
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_component_vpd_get(
            type=SpType.SLED,
            slot=1,
            component="component",
        )
        """
        _response = self._raw_client.sp_component_vpd_get(type, slot, component, request_options=request_options)
        return _response.data

    def sp_ereports_ingest(
        self,
        type: SpType,
        slot: int,
        *,
        limit: int,
        restart_id: EreporterRestartUuid,
        committed: typing.Optional[Ena] = None,
        start_at: typing.Optional[Ena] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ereports:
        """
        Query parameters provide the ENAs of the initial ereport in the returned tranche, the SP's restart ID that the control plane believes is current, and the (optional) last committed ENA.

        Parameters
        ----------
        type : SpType

        slot : int

        limit : int
            Maximum number of ereports to return in this tranche.

        restart_id : EreporterRestartUuid
            The restart ID of the reporter at which all other query parameters are valid.

            If this value does not match the reporter's restart ID, the reporter's response will include the current generation, and will start at the earliest known ENA, rather than the provided `start_at` ENA.

        committed : typing.Optional[Ena]
            The ENA of the last ereport committed to persistent storage from the requested reporter restart generation.

            If the restart ID parameter matches the reporter's current restart ID, it is permitted to discard any ereports with ENAs up to and including this value. If the restart ID has changed from the provided one, the reporter will not discard data.

        start_at : typing.Optional[Ena]
            If present, the reporter should not include ENAs earlier than this one in its response, provided that the query's requested restart ID matches the current restart ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ereports
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_ereports_ingest(
            type=SpType.SLED,
            slot=1,
            limit=1,
            restart_id="restart_id",
        )
        """
        _response = self._raw_client.sp_ereports_ingest(
            type,
            slot,
            limit=limit,
            restart_id=restart_id,
            committed=committed,
            start_at=start_at,
            request_options=request_options,
        )
        return _response.data

    def sp_host_phase2progress_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostPhase2Progress:
        """
        This method can be used as an indirect progress report for how far along a host is when it is booting via the MGS -> SP -> UART recovery path. This path is used to install the trampoline image containing installinator to recover a sled.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostPhase2Progress
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_host_phase2progress_get(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_host_phase2progress_get(type, slot, request_options=request_options)
        return _response.data

    def sp_host_phase2progress_delete(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_host_phase2progress_delete(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_host_phase2progress_delete(type, slot, request_options=request_options)
        return _response.data

    def sp_installinator_image_id_set(
        self,
        type: SpType,
        slot: int,
        *,
        control_plane: str,
        host_phase2: str,
        update_id: MupdateUuid,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This value can be read by the host via IPCC; see the `ipcc` crate.

        Parameters
        ----------
        type : SpType

        slot : int

        control_plane : str

        host_phase2 : str

        update_id : MupdateUuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_installinator_image_id_set(
            type=SpType.SLED,
            slot=1,
            control_plane="control_plane",
            host_phase2="host_phase_2",
            update_id="update_id",
        )
        """
        _response = self._raw_client.sp_installinator_image_id_set(
            type,
            slot,
            control_plane=control_plane,
            host_phase2=host_phase2,
            update_id=update_id,
            request_options=request_options,
        )
        return _response.data

    def sp_installinator_image_id_delete(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_installinator_image_id_delete(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_installinator_image_id_delete(type, slot, request_options=request_options)
        return _response.data

    def sp_power_state_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PowerState:
        """
        Note that if the sled is in A3, the SP is powered off and will not be able to respond; use the ignition control endpoints for those cases.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PowerState
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_power_state_get(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_power_state_get(type, slot, request_options=request_options)
        return _response.data

    def sp_power_state_set(
        self, type: SpType, slot: int, *, request: PowerState, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Note that if the sled is in A3, the SP is powered off and will not be able to respond; use the ignition control endpoints for those cases.

        Parameters
        ----------
        type : SpType

        slot : int

        request : PowerState

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, PowerState, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_power_state_set(
            type=SpType.SLED,
            slot=1,
            request=PowerState.A0,
        )
        """
        _response = self._raw_client.sp_power_state_set(type, slot, request=request, request_options=request_options)
        return _response.data

    def sp_sensor_read_value(
        self, type: SpType, slot: int, sensor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpSensorReading:
        """
        Sensor IDs come from the host topo tree.

        Parameters
        ----------
        type : SpType

        slot : int

        sensor_id : int
            ID for the sensor on the SP.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpSensorReading
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_sensor_read_value(
            type=SpType.SLED,
            slot=1,
            sensor_id=1,
        )
        """
        _response = self._raw_client.sp_sensor_read_value(type, slot, sensor_id, request_options=request_options)
        return _response.data

    def sp_startup_options_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostStartupOptions:
        """
        This endpoint will currently fail for any `SpType` other than `SpType::Sled`.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostStartupOptions
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_startup_options_get(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_startup_options_get(type, slot, request_options=request_options)
        return _response.data

    def sp_startup_options_set(
        self,
        type: SpType,
        slot: int,
        *,
        boot_net: bool,
        boot_ramdisk: bool,
        bootrd: bool,
        kbm: bool,
        kmdb: bool,
        kmdb_boot: bool,
        phase2recovery_mode: bool,
        prom: bool,
        verbose: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint will currently fail for any `SpType` other than `SpType::Sled`.

        Parameters
        ----------
        type : SpType

        slot : int

        boot_net : bool

        boot_ramdisk : bool

        bootrd : bool

        kbm : bool

        kmdb : bool

        kmdb_boot : bool

        phase2recovery_mode : bool

        prom : bool

        verbose : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_startup_options_set(
            type=SpType.SLED,
            slot=1,
            boot_net=True,
            boot_ramdisk=True,
            bootrd=True,
            kbm=True,
            kmdb=True,
            kmdb_boot=True,
            phase2recovery_mode=True,
            prom=True,
            verbose=True,
        )
        """
        _response = self._raw_client.sp_startup_options_set(
            type,
            slot,
            boot_net=boot_net,
            boot_ramdisk=boot_ramdisk,
            bootrd=bootrd,
            kbm=kbm,
            kmdb=kmdb,
            kmdb_boot=kmdb_boot,
            phase2recovery_mode=phase2recovery_mode,
            prom=prom,
            verbose=verbose,
            request_options=request_options,
        )
        return _response.data

    def sp_task_dump_count(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> int:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_task_dump_count(
            type=SpType.SLED,
            slot=1,
        )
        """
        _response = self._raw_client.sp_task_dump_count(type, slot, request_options=request_options)
        return _response.data

    def sp_task_dump_get(
        self, type: SpType, slot: int, task_dump_index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskDump:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        task_dump_index : int
            The index of the task dump to be read.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDump
            successful operation

        Examples
        --------
        from fern import FernApi, SpType

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.sp_task_dump_get(
            type=SpType.SLED,
            slot=1,
            task_dump_index=1,
        )
        """
        _response = self._raw_client.sp_task_dump_get(type, slot, task_dump_index, request_options=request_options)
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
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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

    async def ignition_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SpIgnitionInfo]:
        """
        Retreive information for all SPs via the Ignition controller. This is lower latency and has fewer possible failure modes than querying the SP over the management network.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpIgnitionInfo]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ignition_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.ignition_list(request_options=request_options)
        return _response.data

    async def ignition_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpIgnitionInfo:
        """
        Retreive information for an SP via the Ignition controller. This is lower latency and has fewer possible failure modes than querying the SP over the management network.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpIgnitionInfo
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ignition_get(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ignition_get(type, slot, request_options=request_options)
        return _response.data

    async def ignition_command(
        self,
        type: SpType,
        slot: int,
        command: IgnitionCommand,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint can be used to transition a target between A2 and A3 (via power-on / power-off) or reset it.

        The management network traffic caused by requests to this endpoint is between this MGS instance and its local ignition controller, _not_ the SP targeted by the command.

        Parameters
        ----------
        type : SpType

        slot : int

        command : IgnitionCommand
            Ignition command to perform on the targeted SP.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IgnitionCommand, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ignition_command(
                type=SpType.SLED,
                slot=1,
                command=IgnitionCommand.POWER_ON,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ignition_command(type, slot, command, request_options=request_options)
        return _response.data

    async def sp_all_ids(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[SpIdentifier]:
        """
        find and communicate with.

        Note that unlike most MGS endpoints, this endpoint does not send any communication on the management network.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpIdentifier]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_all_ids()


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_all_ids(request_options=request_options)
        return _response.data

    async def sp_local_switch_id(self, *, request_options: typing.Optional[RequestOptions] = None) -> SpIdentifier:
        """
        Note that most MGS endpoints behave identically regardless of which scrimlet the MGS instance is running on; this one, however, is intentionally different. This endpoint is _probably_ only useful for clients communicating with MGS over localhost (i.e., other services in the switch zone) who need to know which sidecar they are connected to.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpIdentifier
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_local_switch_id()


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_local_switch_id(request_options=request_options)
        return _response.data

    async def recovery_host_phase2upload(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HostPhase2RecoveryImageId:
        """
        host/SP control uart.

        MGS caches this image in memory and is limited to a small, fixed number of images (potentially 1). Uploading a new image may evict the least-recently-requested image if our cache is already full.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostPhase2RecoveryImageId
            successful operation
        """
        _response = await self._raw_client.recovery_host_phase2upload(request=request, request_options=request_options)
        return _response.data

    async def sp_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpState:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpState
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_get(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_get(type, slot, request_options=request_options)
        return _response.data

    async def sp_component_list(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpComponentList:
        """
        A component is a distinct entity under an SP's direct control. This lists all those components for a given SP.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpComponentList
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_list(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_list(type, slot, request_options=request_options)
        return _response.data

    async def sp_component_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SpComponentDetails]:
        """
        This can be useful, for example, to poll the state of a component if another interface has changed the power state of a component or updated a component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SpComponentDetails]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_get(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_get(type, slot, component, request_options=request_options)
        return _response.data

    async def sp_component_active_slot_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpComponentFirmwareSlot:
        """
        Note that the meaning of "current" in "currently-active" may vary depending on the component: for example, it may mean "the actively-running slot" or "the slot that will become active the next time the component is booted".

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpComponentFirmwareSlot
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_active_slot_get(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_active_slot_get(
            type, slot, component, request_options=request_options
        )
        return _response.data

    async def sp_component_active_slot_set(
        self,
        type: SpType,
        slot_: int,
        component: str,
        *,
        persist: bool,
        slot: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Note that the meaning of "current" in "currently-active" may vary depending on the component: for example, it may mean "the actively-running slot" or "the slot that will become active the next time the component is booted".

        Parameters
        ----------
        type : SpType

        slot_ : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        persist : bool
            Persist this choice of active slot.

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_active_slot_set(
                type=SpType.SLED,
                slot_=1,
                component="component",
                persist=True,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_active_slot_set(
            type, slot_, component, persist=persist, slot=slot, request_options=request_options
        )
        return _response.data

    async def sp_component_caboose_get(
        self,
        type: SpType,
        slot: int,
        component: str,
        *,
        firmware_slot: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpComponentCaboose:
        """
        Not all components have a caboose.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            The firmware slot to for which we want to request caboose information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpComponentCaboose
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_caboose_get(
                type=SpType.SLED,
                slot=1,
                component="component",
                firmware_slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_caboose_get(
            type, slot, component, firmware_slot=firmware_slot, request_options=request_options
        )
        return _response.data

    async def sp_rot_cfpa_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RotCfpa:
        """
        This endpoint is only valid for the `rot` component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RotCfpa
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_rot_cfpa_get(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_rot_cfpa_get(type, slot, component, request_options=request_options)
        return _response.data

    async def sp_component_clear_status(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        For components that maintain event counters (e.g., the sidecar `monorail`), this will reset the event counters to zero.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_clear_status(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_clear_status(
            type, slot, component, request_options=request_options
        )
        return _response.data

    async def sp_rot_cmpa_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RotCmpa:
        """
        This endpoint is only valid for the `rot` component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RotCmpa
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_rot_cmpa_get(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_rot_cmpa_get(type, slot, component, request_options=request_options)
        return _response.data

    async def sp_component_hash_firmware_get(
        self,
        type: SpType,
        slot: int,
        component: str,
        firmware_slot: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComponentFirmwareHashStatus:
        """
        This endpoint is only valid for the `host-boot-flash` component.

        Computing the hash takes several seconds; this endpoint returns the current status. If the status is `HashNotStarted`, callers should start hashing using `sp_component_hash_firmware_start()`. If the status is `HashInProgress`, callers should wait a bit then call this endpoint again.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            Firmware slot of the component.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComponentFirmwareHashStatus
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_hash_firmware_get(
                type=SpType.SLED,
                slot=1,
                component="component",
                firmware_slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_hash_firmware_get(
            type, slot, component, firmware_slot, request_options=request_options
        )
        return _response.data

    async def sp_component_hash_firmware_start(
        self,
        type: SpType,
        slot: int,
        component: str,
        firmware_slot: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint is only valid for the `host-boot-flash` component.

        Computing the hash takes several seconds; callers should poll for results using `sp_component_hash_firmware_get()`. In general they should call `sp_component_hash_firmware_get()` first anyway, as the hashes are cached in the SP and may already be ready.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            Firmware slot of the component.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_hash_firmware_start(
                type=SpType.SLED,
                slot=1,
                component="component",
                firmware_slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_hash_firmware_start(
            type, slot, component, firmware_slot, request_options=request_options
        )
        return _response.data

    async def sp_component_reset(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_reset(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_reset(type, slot, component, request_options=request_options)
        return _response.data

    async def sp_rot_boot_info(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RotState:
        """
        This endpoint is only valid for the `rot` component.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RotState
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_rot_boot_info(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_rot_boot_info(type, slot, component, request_options=request_options)
        return _response.data

    async def sp_component_serial_console_attach(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        component's serial console.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_serial_console_attach(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_serial_console_attach(
            type, slot, component, request_options=request_options
        )
        return _response.data

    async def sp_component_serial_console_detach(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        serial console, if such a connection exists.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_serial_console_detach(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_serial_console_detach(
            type, slot, component, request_options=request_options
        )
        return _response.data

    async def sp_component_update(
        self,
        type: SpType,
        slot: int,
        component: str,
        *,
        firmware_slot: int,
        id: str,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a component of an SP according to its specific update mechanism. This interface is generic for all component types, but resolves to a mechanism specific to the given component type. This may fail for a variety of reasons including the update bundle being invalid or improperly specified or due to an error originating from the SP itself.

        Note that not all components may be updated; components without known update mechanisms will return an error without any inspection of the update bundle.

        Updating the SP itself is done via the component name `sp`.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        firmware_slot : int
            The update slot to apply this image to. Supply 0 if the component only has one update slot.

        id : str
            An identifier for this update.

            This ID applies to this single instance of the API call; it is not an ID of `image` itself. Multiple API calls with the same `image` should use different IDs.

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.sp_component_update(
            type, slot, component, firmware_slot=firmware_slot, id=id, request=request, request_options=request_options
        )
        return _response.data

    async def sp_component_update_abort(
        self,
        type: SpType,
        slot: int,
        component: str,
        *,
        id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Aborting an update to the SP itself is done via the component name `sp`.

        On a successful return, the update corresponding to the given UUID will no longer be in progress (either aborted or applied).

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        id : str
            The ID of the update to abort.

            If the SP is currently receiving an update with this ID, it will be aborted.

            If the SP is currently receiving an update with a different ID, the abort request will fail.

            If the SP is not currently receiving any update, the request to abort should succeed but will not have actually done anything.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_update_abort(
                type=SpType.SLED,
                slot=1,
                component="component",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_update_abort(
            type, slot, component, id=id, request_options=request_options
        )
        return _response.data

    async def sp_component_update_status(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpUpdateStatus:
        """
        Getting the status of an update to the SP itself is done via the component name `sp`.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpUpdateStatus
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_update_status(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_update_status(
            type, slot, component, request_options=request_options
        )
        return _response.data

    async def sp_component_vpd_get(
        self, type: SpType, slot: int, component: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComponentVpd:
        """
        Not all components have VPD. This endpoint will return an error if the requested component does not advertise the `HAS_VPD` DeviceCapability bit.

        Parameters
        ----------
        type : SpType

        slot : int

        component : str
            ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComponentVpd
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_component_vpd_get(
                type=SpType.SLED,
                slot=1,
                component="component",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_component_vpd_get(type, slot, component, request_options=request_options)
        return _response.data

    async def sp_ereports_ingest(
        self,
        type: SpType,
        slot: int,
        *,
        limit: int,
        restart_id: EreporterRestartUuid,
        committed: typing.Optional[Ena] = None,
        start_at: typing.Optional[Ena] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ereports:
        """
        Query parameters provide the ENAs of the initial ereport in the returned tranche, the SP's restart ID that the control plane believes is current, and the (optional) last committed ENA.

        Parameters
        ----------
        type : SpType

        slot : int

        limit : int
            Maximum number of ereports to return in this tranche.

        restart_id : EreporterRestartUuid
            The restart ID of the reporter at which all other query parameters are valid.

            If this value does not match the reporter's restart ID, the reporter's response will include the current generation, and will start at the earliest known ENA, rather than the provided `start_at` ENA.

        committed : typing.Optional[Ena]
            The ENA of the last ereport committed to persistent storage from the requested reporter restart generation.

            If the restart ID parameter matches the reporter's current restart ID, it is permitted to discard any ereports with ENAs up to and including this value. If the restart ID has changed from the provided one, the reporter will not discard data.

        start_at : typing.Optional[Ena]
            If present, the reporter should not include ENAs earlier than this one in its response, provided that the query's requested restart ID matches the current restart ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ereports
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_ereports_ingest(
                type=SpType.SLED,
                slot=1,
                limit=1,
                restart_id="restart_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_ereports_ingest(
            type,
            slot,
            limit=limit,
            restart_id=restart_id,
            committed=committed,
            start_at=start_at,
            request_options=request_options,
        )
        return _response.data

    async def sp_host_phase2progress_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostPhase2Progress:
        """
        This method can be used as an indirect progress report for how far along a host is when it is booting via the MGS -> SP -> UART recovery path. This path is used to install the trampoline image containing installinator to recover a sled.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostPhase2Progress
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_host_phase2progress_get(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_host_phase2progress_get(type, slot, request_options=request_options)
        return _response.data

    async def sp_host_phase2progress_delete(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_host_phase2progress_delete(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_host_phase2progress_delete(type, slot, request_options=request_options)
        return _response.data

    async def sp_installinator_image_id_set(
        self,
        type: SpType,
        slot: int,
        *,
        control_plane: str,
        host_phase2: str,
        update_id: MupdateUuid,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This value can be read by the host via IPCC; see the `ipcc` crate.

        Parameters
        ----------
        type : SpType

        slot : int

        control_plane : str

        host_phase2 : str

        update_id : MupdateUuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_installinator_image_id_set(
                type=SpType.SLED,
                slot=1,
                control_plane="control_plane",
                host_phase2="host_phase_2",
                update_id="update_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_installinator_image_id_set(
            type,
            slot,
            control_plane=control_plane,
            host_phase2=host_phase2,
            update_id=update_id,
            request_options=request_options,
        )
        return _response.data

    async def sp_installinator_image_id_delete(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_installinator_image_id_delete(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_installinator_image_id_delete(type, slot, request_options=request_options)
        return _response.data

    async def sp_power_state_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PowerState:
        """
        Note that if the sled is in A3, the SP is powered off and will not be able to respond; use the ignition control endpoints for those cases.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PowerState
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_power_state_get(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_power_state_get(type, slot, request_options=request_options)
        return _response.data

    async def sp_power_state_set(
        self, type: SpType, slot: int, *, request: PowerState, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Note that if the sled is in A3, the SP is powered off and will not be able to respond; use the ignition control endpoints for those cases.

        Parameters
        ----------
        type : SpType

        slot : int

        request : PowerState

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PowerState, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_power_state_set(
                type=SpType.SLED,
                slot=1,
                request=PowerState.A0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_power_state_set(
            type, slot, request=request, request_options=request_options
        )
        return _response.data

    async def sp_sensor_read_value(
        self, type: SpType, slot: int, sensor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpSensorReading:
        """
        Sensor IDs come from the host topo tree.

        Parameters
        ----------
        type : SpType

        slot : int

        sensor_id : int
            ID for the sensor on the SP.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpSensorReading
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_sensor_read_value(
                type=SpType.SLED,
                slot=1,
                sensor_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_sensor_read_value(type, slot, sensor_id, request_options=request_options)
        return _response.data

    async def sp_startup_options_get(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HostStartupOptions:
        """
        This endpoint will currently fail for any `SpType` other than `SpType::Sled`.

        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostStartupOptions
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_startup_options_get(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_startup_options_get(type, slot, request_options=request_options)
        return _response.data

    async def sp_startup_options_set(
        self,
        type: SpType,
        slot: int,
        *,
        boot_net: bool,
        boot_ramdisk: bool,
        bootrd: bool,
        kbm: bool,
        kmdb: bool,
        kmdb_boot: bool,
        phase2recovery_mode: bool,
        prom: bool,
        verbose: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        This endpoint will currently fail for any `SpType` other than `SpType::Sled`.

        Parameters
        ----------
        type : SpType

        slot : int

        boot_net : bool

        boot_ramdisk : bool

        bootrd : bool

        kbm : bool

        kmdb : bool

        kmdb_boot : bool

        phase2recovery_mode : bool

        prom : bool

        verbose : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_startup_options_set(
                type=SpType.SLED,
                slot=1,
                boot_net=True,
                boot_ramdisk=True,
                bootrd=True,
                kbm=True,
                kmdb=True,
                kmdb_boot=True,
                phase2recovery_mode=True,
                prom=True,
                verbose=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_startup_options_set(
            type,
            slot,
            boot_net=boot_net,
            boot_ramdisk=boot_ramdisk,
            bootrd=bootrd,
            kbm=kbm,
            kmdb=kmdb,
            kmdb_boot=kmdb_boot,
            phase2recovery_mode=phase2recovery_mode,
            prom=prom,
            verbose=verbose,
            request_options=request_options,
        )
        return _response.data

    async def sp_task_dump_count(
        self, type: SpType, slot: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> int:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_task_dump_count(
                type=SpType.SLED,
                slot=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_task_dump_count(type, slot, request_options=request_options)
        return _response.data

    async def sp_task_dump_get(
        self, type: SpType, slot: int, task_dump_index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskDump:
        """
        Parameters
        ----------
        type : SpType

        slot : int

        task_dump_index : int
            The index of the task dump to be read.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskDump
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpType

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sp_task_dump_get(
                type=SpType.SLED,
                slot=1,
                task_dump_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sp_task_dump_get(
            type, slot, task_dump_index, request_options=request_options
        )
        return _response.data
