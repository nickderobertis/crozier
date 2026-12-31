

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SignedMessageSignature(UniversalBaseModel):
    full_sig: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fullSig"), pydantic.Field(alias="fullSig")
    ] = None
    r: typing.Optional[str] = None
    s: typing.Optional[str] = None
    v: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
