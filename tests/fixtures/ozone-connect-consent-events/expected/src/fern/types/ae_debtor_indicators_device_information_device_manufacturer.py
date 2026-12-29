

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeDebtorIndicatorsDeviceInformationDeviceManufacturer(UniversalBaseModel):
    model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Model"),
        pydantic.Field(alias="Model", description="Device model name"),
    ] = None
    """
    Device model name
    """

    manufacturer: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Manufacturer"),
        pydantic.Field(alias="Manufacturer", description="Device manufacturer"),
    ] = None
    """
    Device manufacturer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
