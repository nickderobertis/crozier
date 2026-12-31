

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RemoveInvalidRowsSettings(UniversalBaseModel):
    enabled: bool
    threshold: int
    block_list: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="blockList"), pydantic.Field(alias="blockList")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
