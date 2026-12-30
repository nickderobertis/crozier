

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .share_access_right_access_type import ShareAccessRightAccessType


class ShareAccessRight(UniversalBaseModel):
    """
    Specifies the mapping between this particular user and the type of access he has on shares on this device.
    """

    access_type: typing_extensions.Annotated[
        ShareAccessRightAccessType,
        FieldMetadata(alias="accessType"),
        pydantic.Field(alias="accessType", description="Type of access to be allowed on the share for this user."),
    ]
    """
    Type of access to be allowed on the share for this user.
    """

    share_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="shareId"), pydantic.Field(alias="shareId", description="The share ID.")
    ]
    """
    The share ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
