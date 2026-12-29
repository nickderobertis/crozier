

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .beam import Beam


class TiedArrayBeams(UniversalBaseModel):
    """
    Tied Array Beam argument lists.
    """

    pst_beams: typing.Optional[typing.List[Beam]] = None
    pss_beams: typing.Optional[typing.List[Beam]] = None
    vlbi_beams: typing.Optional[typing.List[Beam]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
