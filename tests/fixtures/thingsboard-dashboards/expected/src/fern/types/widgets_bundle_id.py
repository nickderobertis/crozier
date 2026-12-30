

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .widgets_bundle_id_entity_type import WidgetsBundleIdEntityType


class WidgetsBundleId(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    ID of the entity, time-based UUID v1
    """

    entity_type: typing_extensions.Annotated[
        WidgetsBundleIdEntityType,
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType", description="string"),
    ]
    """
    string
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
