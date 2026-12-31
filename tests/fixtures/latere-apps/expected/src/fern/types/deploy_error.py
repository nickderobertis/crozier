

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeployError(UniversalBaseModel):
    """
    The error that ended a failed or refused deploy. Null on a deploy that has none.
    """

    code: str = pydantic.Field()
    """
    The code of the failure, such as `build_failed`.
    """

    message: str = pydantic.Field()
    """
    The developer detail recorded with it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
