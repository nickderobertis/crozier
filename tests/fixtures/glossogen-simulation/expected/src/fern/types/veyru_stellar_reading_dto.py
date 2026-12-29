

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VeyruStellarReadingDto(UniversalBaseModel):
    """
    Per-round stellar parameters shaping the Veyru procedure mapping.
    """

    offset: int
    hold_duration: int
    starting_face: str
    intensity_level: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
