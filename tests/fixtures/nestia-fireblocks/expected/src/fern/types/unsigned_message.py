

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UnsignedMessage(UniversalBaseModel):
    content: str
    bip44address_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="bip44addressIndex"), pydantic.Field(alias="bip44addressIndex")
    ] = None
    bip44change: typing.Optional[float] = None
    derivation_path: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="derivationPath"),
        pydantic.Field(alias="derivationPath"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
