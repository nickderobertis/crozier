

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AePartyIdentityEvidenceAttachment(UniversalBaseModel):
    """
    Identifier referring to the transaction
    """

    desc: str = pydantic.Field()
    """
    Description of the document. This can be the filename or just an explanation of the content.
    """

    content_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="Content (MIME) type of the document"),
    ]
    """
    Content (MIME) type of the document
    """

    content: str = pydantic.Field()
    """
    Base64 encoded representation of the document content
    """

    txn: str = pydantic.Field()
    """
    Identifier referring to the transaction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
