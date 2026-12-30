

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .plugin_descriptor import PluginDescriptor
from .plugin_scan_result_failures_item import PluginScanResultFailuresItem


class PluginScanResult(UniversalBaseModel):
    scanned_at: typing_extensions.Annotated[int, FieldMetadata(alias="scannedAt"), pydantic.Field(alias="scannedAt")]
    inventory: typing.List[PluginDescriptor]
    failures: typing.List[PluginScanResultFailuresItem]
    roots: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
