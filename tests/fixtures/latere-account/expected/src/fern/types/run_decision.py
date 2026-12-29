

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunDecision(UniversalBaseModel):
    changes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The ids of the changes the decision names, every one it applies to when absent or empty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
