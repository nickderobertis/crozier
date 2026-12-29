

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rot_cfpa_slot import RotCfpaSlot


class RotCfpa(UniversalBaseModel):
    base64data: typing_extensions.Annotated[
        str, FieldMetadata(alias="base64_data"), pydantic.Field(alias="base64_data")
    ]
    slot: RotCfpaSlot

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
