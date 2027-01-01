

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PreparationPolicy(UniversalBaseModel):
    keep_folder: typing_extensions.Annotated[
        bool, FieldMetadata(alias="KeepFolder"), pydantic.Field(alias="KeepFolder")
    ]
    keep_images: typing_extensions.Annotated[
        bool, FieldMetadata(alias="KeepImages"), pydantic.Field(alias="KeepImages")
    ]
    only_id: typing_extensions.Annotated[bool, FieldMetadata(alias="OnlyID"), pydantic.Field(alias="OnlyID")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
