

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TotpDeviceList(UniversalBaseModel):
    id: int
    name: str = pydantic.Field()
    """
    User's full name (alphanumeric, spaces, hyphens, dots)
    """

    email: str = pydantic.Field()
    """
    User's email address
    """

    confirmed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is this device ready for use?
    """

    user_id: int = pydantic.Field()
    """
    The user that this device belongs to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
