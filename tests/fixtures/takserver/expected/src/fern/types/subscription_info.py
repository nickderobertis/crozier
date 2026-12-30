

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .group import Group
from .remote_subscription_metrics import RemoteSubscriptionMetrics


class SubscriptionInfo(UniversalBaseModel):
    dn: typing.Optional[str] = None
    callsign: typing.Optional[str] = None
    client_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientUid"), pydantic.Field(alias="clientUid")
    ] = None
    last_report_milliseconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastReportMilliseconds"),
        pydantic.Field(alias="lastReportMilliseconds"),
    ] = None
    tak_client: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="takClient"), pydantic.Field(alias="takClient")
    ] = None
    tak_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="takVersion"), pydantic.Field(alias="takVersion")
    ] = None
    username: typing.Optional[str] = None
    groups: typing.Optional[typing.List[Group]] = None
    role: typing.Optional[str] = None
    team: typing.Optional[str] = None
    ip_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ipAddress"), pydantic.Field(alias="ipAddress")
    ] = None
    port: typing.Optional[str] = None
    pending_writes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pendingWrites"), pydantic.Field(alias="pendingWrites")
    ] = None
    num_processed: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numProcessed"), pydantic.Field(alias="numProcessed")
    ] = None
    protocol: typing.Optional[str] = None
    xpath: typing.Optional[str] = None
    subscription_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subscriptionUid"), pydantic.Field(alias="subscriptionUid")
    ] = None
    app_framerate: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appFramerate"), pydantic.Field(alias="appFramerate")
    ] = None
    battery: typing.Optional[str] = None
    battery_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="batteryStatus"), pydantic.Field(alias="batteryStatus")
    ] = None
    battery_temp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="batteryTemp"), pydantic.Field(alias="batteryTemp")
    ] = None
    device_data_rx: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deviceDataRx"), pydantic.Field(alias="deviceDataRx")
    ] = None
    device_data_tx: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deviceDataTx"), pydantic.Field(alias="deviceDataTx")
    ] = None
    heap_current_size: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="heapCurrentSize"), pydantic.Field(alias="heapCurrentSize")
    ] = None
    heap_free_size: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="heapFreeSize"), pydantic.Field(alias="heapFreeSize")
    ] = None
    heap_max_size: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="heapMaxSize"), pydantic.Field(alias="heapMaxSize")
    ] = None
    device_ip_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deviceIPAddress"), pydantic.Field(alias="deviceIPAddress")
    ] = None
    storage_available: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storageAvailable"), pydantic.Field(alias="storageAvailable")
    ] = None
    storage_total: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storageTotal"), pydantic.Field(alias="storageTotal")
    ] = None
    incognito: typing.Optional[bool] = None
    handler_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="handlerType"), pydantic.Field(alias="handlerType")
    ] = None
    last_report_diff_milliseconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastReportDiffMilliseconds"),
        pydantic.Field(alias="lastReportDiffMilliseconds"),
    ] = None
    metrics: typing.Optional[RemoteSubscriptionMetrics] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
