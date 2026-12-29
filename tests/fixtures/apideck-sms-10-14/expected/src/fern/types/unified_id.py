

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UnifiedId(UniversalBaseModel):
    """
    A object containing a unique identifier for the resource that was created, updated, or deleted.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
