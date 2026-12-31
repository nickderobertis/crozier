

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dependency import Dependency


class Dependencies(UniversalBaseModel):
    """
    CNAB Dependencies extension
    """

    requires: typing.Optional[typing.Dict[str, Dependency]] = pydantic.Field(default=None)
    """
    Dependent bundles required by this bundle
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
