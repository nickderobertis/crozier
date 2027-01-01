

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_role import UserRole


class ApplicationAsset(UniversalBaseModel):
    user_roles: typing_extensions.Annotated[
        typing.Optional[typing.List[UserRole]],
        FieldMetadata(alias="userRoles"),
        pydantic.Field(alias="userRoles", description="User roles available for the application."),
    ] = None
    """
    User roles available for the application.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
