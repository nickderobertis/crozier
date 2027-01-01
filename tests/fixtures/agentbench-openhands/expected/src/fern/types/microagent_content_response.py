

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MicroagentContentResponse(UniversalBaseModel):
    """
    Response model for individual microagent content endpoint.
    """

    content: str
    path: str
    triggers: typing.Optional[typing.List[str]] = None
    git_provider: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
