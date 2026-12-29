

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .science_programme import ScienceProgramme


class ObservingBlock(UniversalBaseModel):
    obs_block_id: str
    name: typing.Optional[str] = None
    sbd_ids: typing.Optional[typing.List[str]] = None
    science_programmes: typing.Optional[typing.List[ScienceProgramme]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
