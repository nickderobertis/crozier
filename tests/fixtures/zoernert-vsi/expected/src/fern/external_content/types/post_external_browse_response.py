

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .post_external_browse_response_metadata import PostExternalBrowseResponseMetadata


class PostExternalBrowseResponse(UniversalBaseModel):
    url: typing.Optional[str] = None
    title: typing.Optional[str] = None
    content: typing.Optional[str] = None
    extracted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="extractedAt"), pydantic.Field(alias="extractedAt")
    ] = None
    metadata: typing.Optional[PostExternalBrowseResponseMetadata] = None
    extraction_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="extractionType"), pydantic.Field(alias="extractionType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
