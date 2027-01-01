

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebAppCredential(UniversalBaseModel):
    uid: str = pydantic.Field()
    """
    UID of the credential
    """

    data: str = pydantic.Field()
    """
    Credential data
    """

    users: typing.List[str] = pydantic.Field()
    """
    UIDs of users assigned to the credential
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
