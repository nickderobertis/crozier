

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entity_id import EntityId


class WidgetBundleInfo(UniversalBaseModel):
    id: typing.Optional[EntityId] = pydantic.Field(default=None)
    """
    JSON object with the entity Id. 
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Entity Name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
