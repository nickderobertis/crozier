

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .coordinate_sequence_factory import CoordinateSequenceFactory
from .precision_model import PrecisionModel


class GeometryFactory(UniversalBaseModel):
    precision_model: typing_extensions.Annotated[
        typing.Optional[PrecisionModel], FieldMetadata(alias="precisionModel"), pydantic.Field(alias="precisionModel")
    ] = None
    coordinate_sequence_factory: typing_extensions.Annotated[
        typing.Optional[CoordinateSequenceFactory],
        FieldMetadata(alias="coordinateSequenceFactory"),
        pydantic.Field(alias="coordinateSequenceFactory"),
    ] = None
    srid: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
