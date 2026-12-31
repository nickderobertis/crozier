

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .master_profile_link_type import MasterProfileLinkType


class MasterProfileLink(UniversalBaseModel):
    id: typing.Optional[str] = None
    type: typing.Optional[MasterProfileLinkType] = None
    label: typing.Optional[str] = None
    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
