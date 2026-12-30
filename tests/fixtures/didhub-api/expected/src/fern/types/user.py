

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class User(UniversalBaseModel):
    id: str
    username: str
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    roles: typing.List[str] = pydantic.Field()
    """
    User roles (e.g., "admin", "system", "user")
    """

    is_admin: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isAdmin"),
        pydantic.Field(alias="isAdmin", description='Derived from roles array (contains "admin")'),
    ]
    """
    Derived from roles array (contains "admin")
    """

    is_system: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isSystem"),
        pydantic.Field(alias="isSystem", description='Derived from roles array (contains "system")'),
    ]
    """
    Derived from roles array (contains "system")
    """

    is_approved: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isApproved"),
        pydantic.Field(alias="isApproved", description='Derived from roles array (contains "user")'),
    ]
    """
    Derived from roles array (contains "user")
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
