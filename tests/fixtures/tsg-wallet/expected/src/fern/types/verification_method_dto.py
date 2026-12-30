

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_web_key_dto import JsonWebKeyDto


class VerificationMethodDto(UniversalBaseModel):
    id: str
    type: str
    controller: str
    public_key_jwk: typing_extensions.Annotated[
        typing.Optional[JsonWebKeyDto], FieldMetadata(alias="publicKeyJwk"), pydantic.Field(alias="publicKeyJwk")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
