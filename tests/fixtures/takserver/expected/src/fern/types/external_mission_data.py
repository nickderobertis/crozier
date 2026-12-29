

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExternalMissionData(UniversalBaseModel):
    name: typing.Optional[str] = None
    tool: typing.Optional[str] = None
    url_data: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="urlData"), pydantic.Field(alias="urlData")
    ] = None
    notes: typing.Optional[str] = None
    uid: typing.Optional[str] = None
    url_view: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="urlView"), pydantic.Field(alias="urlView")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
