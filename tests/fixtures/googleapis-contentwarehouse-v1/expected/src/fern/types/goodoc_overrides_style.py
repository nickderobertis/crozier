

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoodocOverridesStyle(UniversalBaseModel):
    """
    Extra css styles to apply
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    css attribute name: "margin-left", for eg.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    css attribute vale: "1em", for eg.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
