

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .get_api_v1hardware_response_item_accelerator import GetApiV1HardwareResponseItemAccelerator


class GetApiV1HardwareResponseItem(UniversalBaseModel):
    name: str
    pretty_name: typing_extensions.Annotated[str, FieldMetadata(alias="prettyName"), pydantic.Field(alias="prettyName")]
    cpu: str
    ram: str
    ephemeral_storage: typing_extensions.Annotated[
        str, FieldMetadata(alias="ephemeralStorage"), pydantic.Field(alias="ephemeralStorage")
    ]
    accelerator: typing.Optional[GetApiV1HardwareResponseItemAccelerator] = None
    unit_cost_micro_usd: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="unitCostMicroUSD"), pydantic.Field(alias="unitCostMicroUSD")
    ] = None
    unit_cost_usd: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="unitCostUSD"), pydantic.Field(alias="unitCostUSD")
    ] = None
    unit_label: typing_extensions.Annotated[str, FieldMetadata(alias="unitLabel"), pydantic.Field(alias="unitLabel")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
