

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cont1a_cont2a_leaf2e import Cont1ACont2ALeaf2E


class Cont1ACont2A(UniversalBaseModel):
    """
    The 2nd level container
    """

    leaf2a: typing.Optional[int] = pydantic.Field(default=None)
    """
    Numeric leaf inside Container 2a
    """

    leaf2b: int = pydantic.Field()
    """
    Voltage leaf inside Container 2a
    """

    leaf2c: typing.Optional[str] = pydantic.Field(default=None)
    """
    Read only leaf inside Container 2a
    """

    leaf2d: typing.Optional[int] = pydantic.Field(default=None)
    """
    Another integer inside Container 2a
    """

    leaf2e: typing.Optional[Cont1ACont2ALeaf2E] = None
    leaf2f: typing.Optional[str] = pydantic.Field(default=None)
    """
    binary leaf inside container 2a
    """

    leaf2g: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean leaf inside Container 2a
    """

    leaf2h: typing.Optional[str] = pydantic.Field(default=None)
    """
    UUID leaf inside Container 2a
    """

    leaf2i: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Date and Time leaf inside Container 2a
    """

    leaf2j: typing.Optional[str] = pydantic.Field(default=None)
    """
    yang-identifier leaf inside Container 2a
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
