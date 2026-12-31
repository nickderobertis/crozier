

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse(UniversalBaseModel):
    provisioned_reconfiguration_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="provisionedReconfigurationSupported"),
        pydantic.Field(alias="provisionedReconfigurationSupported"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
