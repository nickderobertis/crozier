

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateUserRequest(UniversalBaseModel):
    username: str
    display_name: typing.Optional[str] = None
    password_hash: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="passwordHash"),
        pydantic.Field(alias="passwordHash", description="SHA-256 hash of password (64 hex characters)"),
    ]
    """
    SHA-256 hash of password (64 hex characters)
    """

    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Roles to assign (e.g., ["admin", "system", "user"]). Admin-only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
