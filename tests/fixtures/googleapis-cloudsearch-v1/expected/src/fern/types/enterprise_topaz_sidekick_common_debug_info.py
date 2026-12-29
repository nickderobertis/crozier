

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnterpriseTopazSidekickCommonDebugInfo(UniversalBaseModel):
    """
    Container of debugging information in all object levels. Extend as needed.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Debug message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
