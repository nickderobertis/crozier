

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider import Provider


class ProviderKeyStatus(UniversalBaseModel):
    """
    Masked key status — never the secret itself.
    """

    is_set: typing_extensions.Annotated[bool, FieldMetadata(alias="isSet"), pydantic.Field(alias="isSet")]
    last4: typing.Optional[str] = None
    provider: Provider
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
