

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SocialGraphApiProtoDelegatedGroupId(UniversalBaseModel):
    """
    Represents a delegated group id, delegated groups refer to groups that are owned by another gaiaId, but this user has access to.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The id for a delegated group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
