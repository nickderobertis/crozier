

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Dashboard(UniversalBaseModel):
    id: str
    name: str
    layout_json: typing_extensions.Annotated[str, FieldMetadata(alias="layoutJson"), pydantic.Field(alias="layoutJson")]
    share_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="shareToken"), pydantic.Field(alias="shareToken")
    ] = None
    created_at: typing_extensions.Annotated[int, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
