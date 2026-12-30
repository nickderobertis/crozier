

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EthTxnResponseSignature(UniversalBaseModel):
    """
    The transaction signature
    """

    type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_type"),
        pydantic.Field(alias="_type", description="Type of the signature"),
    ] = None
    """
    Type of the signature
    """

    network_v: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="networkV"),
        pydantic.Field(alias="networkV", description="Network version"),
    ] = None
    """
    Network version
    """

    r: typing.Optional[str] = pydantic.Field(default=None)
    """
    The R value of the signature
    """

    s: typing.Optional[str] = pydantic.Field(default=None)
    """
    The S value of the signature
    """

    v: typing.Optional[int] = pydantic.Field(default=None)
    """
    The V value of the signature
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
