

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncAssetEditDeleteV1(UniversalBaseModel):
    edit_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="editId"), pydantic.Field(alias="editId", description="Edit ID")
    ]
    """
    Edit ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
