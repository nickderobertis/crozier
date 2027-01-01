

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Copyright(UniversalBaseModel):
    """
    Provides some information about a copyright
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The copyright label to be displayed by the client.
    """

    alt: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description text for the label to be displayed by the client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
