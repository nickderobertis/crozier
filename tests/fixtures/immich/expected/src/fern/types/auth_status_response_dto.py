

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuthStatusResponseDto(UniversalBaseModel):
    expires_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(alias="expiresAt", description="Session expiration date"),
    ] = None
    """
    Session expiration date
    """

    is_elevated: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isElevated"), pydantic.Field(alias="isElevated", description="Is elevated session")
    ]
    """
    Is elevated session
    """

    password: bool = pydantic.Field()
    """
    Has password set
    """

    pin_code: typing_extensions.Annotated[
        bool, FieldMetadata(alias="pinCode"), pydantic.Field(alias="pinCode", description="Has PIN code set")
    ]
    """
    Has PIN code set
    """

    pin_expires_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pinExpiresAt"),
        pydantic.Field(alias="pinExpiresAt", description="PIN expiration date"),
    ] = None
    """
    PIN expiration date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
