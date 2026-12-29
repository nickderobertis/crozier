

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PolicyStatement(UniversalBaseModel):
    action: typing.List[str] = pydantic.Field()
    """
    AWS Policy Actions
    """

    effect: str = pydantic.Field()
    """
    Allow | Deny
    """

    resource: typing.List[str] = pydantic.Field()
    """
    AWS Resource ARNs
    """

    sid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Statement identifier
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
