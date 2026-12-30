

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialDiscoveryExternalEntityKey(UniversalBaseModel):
    """
    An entity key with an obfuscated gaia id that can be used externally.
    """

    email: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    profile_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profileId"),
        pydantic.Field(alias="profileId", description="Obfuscated GAIA id."),
    ] = None
    """
    Obfuscated GAIA id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
