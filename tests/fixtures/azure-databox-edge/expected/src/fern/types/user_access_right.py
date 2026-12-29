

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_access_right_access_type import UserAccessRightAccessType


class UserAccessRight(UniversalBaseModel):
    """
    The mapping between a particular user and the access type on the SMB share.
    """

    access_type: typing_extensions.Annotated[
        UserAccessRightAccessType,
        FieldMetadata(alias="accessType"),
        pydantic.Field(alias="accessType", description="Type of access to be allowed for the user."),
    ]
    """
    Type of access to be allowed for the user.
    """

    user_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="userId"),
        pydantic.Field(alias="userId", description="User ID (already existing in the device)."),
    ]
    """
    User ID (already existing in the device).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
