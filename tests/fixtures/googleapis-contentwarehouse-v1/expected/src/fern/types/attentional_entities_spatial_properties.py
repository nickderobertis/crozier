

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .attentional_entities_spatial_properties_visibility import AttentionalEntitiesSpatialPropertiesVisibility


class AttentionalEntitiesSpatialProperties(UniversalBaseModel):
    """
    Properties of visual mentions (e.g., how they are displayed to the user, visibility, etc.).
    """

    visibility: typing.Optional[AttentionalEntitiesSpatialPropertiesVisibility] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
