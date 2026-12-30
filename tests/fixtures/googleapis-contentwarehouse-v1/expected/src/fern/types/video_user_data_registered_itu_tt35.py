

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoUserDataRegisteredItuTt35(UniversalBaseModel):
    """
    This message contains user data registered itu-t t.35 data
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Counts itu-t t.35 message with the same country code and provider code
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None
    provider_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="providerCode"), pydantic.Field(alias="providerCode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
