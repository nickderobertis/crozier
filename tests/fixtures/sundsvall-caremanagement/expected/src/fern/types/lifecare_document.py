

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LifecareDocument(UniversalBaseModel):
    """
    A Lifecare document, metadata only.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Lifecare document id
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The document title
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The document date as Lifecare reports it
    """

    document_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentType"),
        pydantic.Field(alias="documentType", description="The document type"),
    ] = None
    """
    The document type
    """

    owner_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ownerId"),
        pydantic.Field(alias="ownerId", description="The id of the entity the document belongs to"),
    ] = None
    """
    The id of the entity the document belongs to
    """

    owner_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ownerType"),
        pydantic.Field(alias="ownerType", description="The type of the entity the document belongs to"),
    ] = None
    """
    The type of the entity the document belongs to
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
