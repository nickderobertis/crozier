

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AttachmentDto(UniversalBaseModel):
    """
    Attachment model
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    The attachment category
    """

    name: str = pydantic.Field()
    """
    The attachment name
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    A note on an attachment
    """

    extension: str = pydantic.Field()
    """
    The file extension
    """

    mime_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description="the mime type of the attachment"),
    ]
    """
    the mime type of the attachment
    """

    file: str = pydantic.Field()
    """
    Base64-encoded file (plain text)
    """

    extra_parameters: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="extraParameters"),
        pydantic.Field(alias="extraParameters", description="Extra parameters for the attachment"),
    ] = None
    """
    Extra parameters for the attachment
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
