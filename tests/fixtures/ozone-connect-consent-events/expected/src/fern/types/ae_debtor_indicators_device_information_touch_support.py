

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeDebtorIndicatorsDeviceInformationTouchSupport(UniversalBaseModel):
    supported: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Supported"), pydantic.Field(alias="Supported")
    ] = None
    max_touch_points: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="MaxTouchPoints"), pydantic.Field(alias="MaxTouchPoints")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
