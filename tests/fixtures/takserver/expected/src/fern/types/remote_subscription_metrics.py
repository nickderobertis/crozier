

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RemoteSubscriptionMetrics(UniversalBaseModel):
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
    ip_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ipAddress"), pydantic.Field(alias="ipAddress")
    ] = None
    storage_available: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storageAvailable"), pydantic.Field(alias="storageAvailable")
    ] = None
    storage_total: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storageTotal"), pydantic.Field(alias="storageTotal")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
