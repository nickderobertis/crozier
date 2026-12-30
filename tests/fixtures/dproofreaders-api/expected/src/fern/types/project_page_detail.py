

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_page_round_detail import ProjectPageRoundDetail


class ProjectPageDetail(UniversalBaseModel):
    image: str
    image_url: str
    image_size: int = pydantic.Field()
    """
    Image size in bytes
    """

    state: str
    pagerounds: typing.Optional[typing.List[ProjectPageRoundDetail]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
