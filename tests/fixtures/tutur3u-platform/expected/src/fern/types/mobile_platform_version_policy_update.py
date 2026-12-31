

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MobilePlatformVersionPolicyUpdate(UniversalBaseModel):
    effective_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="effectiveVersion"), pydantic.Field(alias="effectiveVersion")
    ] = None
    minimum_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="minimumVersion"), pydantic.Field(alias="minimumVersion")
    ] = None
    otp_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="otpEnabled"), pydantic.Field(alias="otpEnabled")
    ] = None
    store_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storeUrl"), pydantic.Field(alias="storeUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
