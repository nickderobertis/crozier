

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PairPending(UniversalBaseModel):
    code: str
    device_name: typing_extensions.Annotated[str, FieldMetadata(alias="deviceName"), pydantic.Field(alias="deviceName")]
    platform: str
    created_at: typing_extensions.Annotated[int, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    expires_at: typing_extensions.Annotated[int, FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")]
    approved: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
