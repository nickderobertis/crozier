

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_set_ref import DescriptionSetRef


class DescriptionOverrideMutation(UniversalBaseModel):
    descriptions: DescriptionSetRef
    group_key: typing_extensions.Annotated[str, FieldMetadata(alias="groupKey"), pydantic.Field(alias="groupKey")]
    source: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
