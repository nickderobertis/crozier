

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_content_starburst_version_group import ImageContentStarburstVersionGroup


class ImageContentFlowProtoProd(UniversalBaseModel):
    """
    The subset of FlowProto that we want to go into production AND be stored in ContentSignals.
    """

    starburst: typing.Optional[typing.List[ImageContentStarburstVersionGroup]] = pydantic.Field(default=None)
    """
    Repeated so that multiple versions can exist in prod simultaneously.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
