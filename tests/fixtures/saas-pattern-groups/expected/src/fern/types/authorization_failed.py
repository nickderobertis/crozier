

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .authorization_failed_reason import AuthorizationFailedReason
from .authorization_failed_tag import AuthorizationFailedTag


class AuthorizationFailed(UniversalBaseModel):
    reason: AuthorizationFailedReason
    tag: typing_extensions.Annotated[AuthorizationFailedTag, FieldMetadata(alias="_tag"), pydantic.Field(alias="_tag")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
