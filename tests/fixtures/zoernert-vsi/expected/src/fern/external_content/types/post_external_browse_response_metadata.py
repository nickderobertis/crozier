

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostExternalBrowseResponseMetadata(UniversalBaseModel):
    description: typing.Optional[str] = None
    keywords: typing.Optional[typing.List[str]] = None
    author: typing.Optional[str] = None
    publish_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publishDate"), pydantic.Field(alias="publishDate")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
