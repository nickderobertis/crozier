

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ValidateAccessTokenResponseDto(UniversalBaseModel):
    auth_status: typing_extensions.Annotated[
        bool, FieldMetadata(alias="authStatus"), pydantic.Field(alias="authStatus", description="Authentication status")
    ]
    """
    Authentication status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
