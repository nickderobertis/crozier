

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_content_query_boost_query_boost import ImageContentQueryBoostQueryBoost


class ImageContentQueryBoost(UniversalBaseModel):
    """
    Image content based multipliers. Current usage is in the pamir_section.
    """

    queryboost: typing.Optional[typing.List[ImageContentQueryBoostQueryBoost]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
