

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .freebase_id import FreebaseId


class FreebaseMeasurementUnit(UniversalBaseModel):
    power: typing.Optional[int] = None
    unit: typing.Optional[FreebaseId] = None
    unit_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="unitMid"),
        pydantic.Field(alias="unitMid", description="Deprecated fields."),
    ] = None
    """
    Deprecated fields.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
