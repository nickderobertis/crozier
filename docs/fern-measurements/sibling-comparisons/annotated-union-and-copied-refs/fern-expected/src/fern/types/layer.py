

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .inner import Inner
from .layer_box import LayerBox
from .layer_data_type import LayerDataType
from .layer_kind import LayerKind
from .layer_properties_schema import LayerPropertiesSchema


class Layer(UniversalBaseModel):
    data_type: typing_extensions.Annotated[
        typing.Optional[LayerDataType], FieldMetadata(alias="dataType"), pydantic.Field(alias="dataType")
    ] = None
    kind: typing.Optional[LayerKind] = None
    wrapped: typing.Optional[Inner] = None
    properties_schema: typing_extensions.Annotated[
        typing.Optional[LayerPropertiesSchema],
        FieldMetadata(alias="propertiesSchema"),
        pydantic.Field(alias="propertiesSchema", description="The properties the layer's features carry."),
    ] = None
    """
    The properties the layer's features carry.
    """

    box: typing.Optional[LayerBox] = pydantic.Field(default=None)
    """
    The layer's bounding box.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
