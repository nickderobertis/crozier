

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .authentication_strategy import AuthenticationStrategy


class AuthenticationStrategies(UniversalBaseModel):
    """
    Map of authentication strategies for various scanners, keyed by asset scanner name.
    """

    tarantula_burp_v2: typing_extensions.Annotated[
        typing.Optional[AuthenticationStrategy],
        FieldMetadata(alias="tarantulaBurpV2"),
        pydantic.Field(alias="tarantulaBurpV2"),
    ] = None
    burp: typing.Optional[AuthenticationStrategy] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
