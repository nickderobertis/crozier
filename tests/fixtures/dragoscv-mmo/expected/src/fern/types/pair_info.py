

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PairInfo(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Host name of the companion.
    """

    version: str
    lan_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lanUrl"), pydantic.Field(alias="lanUrl")
    ] = None
    port: int
    pairing_supported: typing_extensions.Annotated[
        bool, FieldMetadata(alias="pairingSupported"), pydantic.Field(alias="pairingSupported")
    ]
    has_token: typing_extensions.Annotated[bool, FieldMetadata(alias="hasToken"), pydantic.Field(alias="hasToken")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
