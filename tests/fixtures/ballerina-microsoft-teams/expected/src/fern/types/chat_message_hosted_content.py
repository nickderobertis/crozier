

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ChatMessageHostedContent(UniversalBaseModel):
    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    content_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentBytes"),
        pydantic.Field(alias="contentBytes", description="Write only. Bytes for the hosted content (such as images)"),
    ] = None
    """
    Write only. Bytes for the hosted content (such as images)
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="Write only. Content type. such as image/png, image/jpg"),
    ] = None
    """
    Write only. Content type. such as image/png, image/jpg
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
