

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_data_multibang_entities_multibang_entity import ImageDataMultibangEntitiesMultibangEntity


class ImageDataMultibangEntities(UniversalBaseModel):
    """
    Multibang kg entities.
    """

    entity: typing.Optional[typing.List[ImageDataMultibangEntitiesMultibangEntity]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
