

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponseAvailableConsumablesItem(
    UniversalBaseModel
):
    type: typing.Optional[str] = None
    sub_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subType"), pydantic.Field(alias="subType")
    ] = None
    unit: typing.Optional[str] = None
    max_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxValue"), pydantic.Field(alias="maxValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
