

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .copley_source_type_metadata import CopleySourceTypeMetadata


class CopleySourceTypeList(UniversalBaseModel):
    source_type_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[CopleySourceTypeMetadata]],
        FieldMetadata(alias="sourceTypeMetadata"),
        pydantic.Field(alias="sourceTypeMetadata"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
