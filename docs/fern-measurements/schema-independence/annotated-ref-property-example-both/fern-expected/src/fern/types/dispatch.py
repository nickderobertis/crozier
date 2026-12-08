

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Dispatch(UniversalBaseModel):
    id: typing.Optional[str] = None
    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Dispatch label
    """

    note: typing.Optional[str] = None
    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Dispatch tag
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
