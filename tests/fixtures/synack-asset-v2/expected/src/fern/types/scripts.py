

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_role_script import UserRoleScript


class Scripts(UniversalBaseModel):
    """
    Map of scripts used by this strategy, keyed by script role.
    """

    authentication: typing.Optional[UserRoleScript] = None
    session_validation: typing_extensions.Annotated[
        typing.Optional[UserRoleScript],
        FieldMetadata(alias="sessionValidation"),
        pydantic.Field(alias="sessionValidation"),
    ] = None
    recorded_login: typing_extensions.Annotated[
        typing.Optional[UserRoleScript], FieldMetadata(alias="recordedLogin"), pydantic.Field(alias="recordedLogin")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
