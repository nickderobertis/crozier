

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProfileSyncResponse(UniversalBaseModel):
    """
    Schema for profile synchronization response.

    Contains the result of profile sync operation.

    Attributes:
        message: Success message indicating whether profile was created or updated
    """

    message: str = pydantic.Field()
    """
    Success message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
