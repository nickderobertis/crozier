

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StatusCredentialDto(UniversalBaseModel):
    self_signed: typing_extensions.Annotated[
        float, FieldMetadata(alias="selfSigned"), pydantic.Field(alias="selfSigned")
    ]
    third_party: typing_extensions.Annotated[
        float, FieldMetadata(alias="thirdParty"), pydantic.Field(alias="thirdParty")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
