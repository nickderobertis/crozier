

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .author import Author
from .info import Info
from .metadata import Metadata
from .observing_block import ObservingBlock


class Project(UniversalBaseModel):
    interface: typing.Optional[str] = None
    prj_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    metadata: typing.Optional[Metadata] = None
    prsl_ref: typing.Optional[str] = None
    author: typing.Optional[Author] = None
    obs_blocks: typing.Optional[typing.List[ObservingBlock]] = None
    info: typing.Optional[Info] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
