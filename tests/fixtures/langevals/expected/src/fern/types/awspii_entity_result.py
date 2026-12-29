

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .awspii_entity_result_name import AwspiiEntityResultName


class AwspiiEntityResult(UniversalBaseModel):
    name: typing_extensions.Annotated[AwspiiEntityResultName, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    score: typing_extensions.Annotated[float, FieldMetadata(alias="Score"), pydantic.Field(alias="Score")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
