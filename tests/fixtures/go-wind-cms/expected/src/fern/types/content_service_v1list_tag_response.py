

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_service_v1tag import ContentServiceV1Tag


class ContentServiceV1ListTagResponse(UniversalBaseModel):
    """
    回应 - 标签列表
    """

    items: typing.Optional[typing.List[ContentServiceV1Tag]] = None
    total: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
