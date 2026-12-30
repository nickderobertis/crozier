

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.plugin_render_status import PluginRenderStatus


class PluginsStatusResponse(UniversalBaseModel):
    inventory: int
    scanned_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="scannedAt"), pydantic.Field(alias="scannedAt")
    ] = None
    renders: typing.List[PluginRenderStatus]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
