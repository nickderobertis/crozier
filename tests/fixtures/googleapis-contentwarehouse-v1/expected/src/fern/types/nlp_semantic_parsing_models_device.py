

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_device_device_type import NlpSemanticParsingModelsDeviceDeviceType
from .nlp_semantic_parsing_models_device_name import NlpSemanticParsingModelsDeviceName


class NlpSemanticParsingModelsDevice(UniversalBaseModel):
    """
    The device to perform an action. Both device_type and device_name are optional and they can coexist: [on my phone]: device_type = PHONE [on my nexus 4]: device_name = "nexus 4" [on my nexus phone]: device_type = PHONE, device_name = "nexus"
    """

    device_name: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsDeviceName],
        FieldMetadata(alias="deviceName"),
        pydantic.Field(alias="deviceName", description="The name of the device (Nexus 5, Nexus 10, etc)."),
    ] = None
    """
    The name of the device (Nexus 5, Nexus 10, etc).
    """

    device_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsDeviceDeviceType],
        FieldMetadata(alias="deviceType"),
        pydantic.Field(alias="deviceType", description="The type of the device (phone, tablet, watch, etc)."),
    ] = None
    """
    The type of the device (phone, tablet, watch, etc).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingModelsDevice)
