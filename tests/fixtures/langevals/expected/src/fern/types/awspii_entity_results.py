

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .awspii_entity_result import AwspiiEntityResult


class AwspiiEntityResults(UniversalBaseModel):
    labels: typing_extensions.Annotated[
        typing.List[AwspiiEntityResult], FieldMetadata(alias="Labels"), pydantic.Field(alias="Labels")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
