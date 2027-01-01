

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LogEndError(UniversalBaseModel):
    """
    Present when the build failed.
    """

    code: str
    component: str = pydantic.Field()
    """
    The component that failed; empty when none is recorded as failed.
    """

    hint: str = pydantic.Field()
    """
    What to do about it.
    """

    message: str = pydantic.Field()
    """
    The sentence of the code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
