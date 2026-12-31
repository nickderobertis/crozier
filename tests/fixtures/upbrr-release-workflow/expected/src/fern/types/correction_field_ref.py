

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .correction_field import CorrectionField


class CorrectionFieldRef(UniversalBaseModel):
    field: CorrectionField
    track_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="trackId"), pydantic.Field(alias="trackId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
