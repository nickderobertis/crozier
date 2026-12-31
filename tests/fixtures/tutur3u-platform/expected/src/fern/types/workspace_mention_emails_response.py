

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkspaceMentionEmailsResponse(UniversalBaseModel):
    email: typing.List[typing.Optional[str]] = pydantic.Field()
    """
    Legacy list of workspace user emails returned under the singular `email` key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
