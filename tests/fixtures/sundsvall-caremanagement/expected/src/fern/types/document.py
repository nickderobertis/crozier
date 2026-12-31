

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .document_status import DocumentStatus


class Document(UniversalBaseModel):
    """
    A document (formal case document) attached to an errand
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandId"),
        pydantic.Field(alias="errandId", description="Errand id this document belongs to"),
    ] = None
    """
    Errand id this document belongs to
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Document type (Lifecare 'Typ'/Dokumenttyp). A municipality-configured value; see the metadata catalogue for a provisional set.
    """

    heading: typing.Optional[str] = pydantic.Field(default=None)
    """
    Heading (Lifecare 'Rubrik')
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text body of the document
    """

    document_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="documentDateTime"),
        pydantic.Field(
            alias="documentDateTime",
            description="Documented date and time (Lifecare 'Datum'/'Tid'), distinct from the system created timestamp",
        ),
    ] = None
    """
    Documented date and time (Lifecare 'Datum'/'Tid'), distinct from the system created timestamp
    """

    status: typing.Optional[DocumentStatus] = pydantic.Field(default=None)
    """
    Write-protection status — WORKING is an editable draft, LOCKED is a finalised record
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy", description="User id of the author (Lifecare 'Upprättad av'/'Ägare')"),
    ] = None
    """
    User id of the author (Lifecare 'Upprättad av'/'Ägare')
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created timestamp
    """

    modified_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifiedBy"),
        pydantic.Field(
            alias="modifiedBy",
            description="User id of the last editor (Lifecare 'Ändrat av'); null until the document has been edited",
        ),
    ] = None
    """
    User id of the last editor (Lifecare 'Ändrat av'); null until the document has been edited
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last modified timestamp; null until the document has been edited
    """

    locked_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lockedBy"),
        pydantic.Field(alias="lockedBy", description="User id of whoever locked the document; null while WORKING"),
    ] = None
    """
    User id of whoever locked the document; null while WORKING
    """

    locked: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when the document was locked (became an upprättad handling); null while WORKING
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
