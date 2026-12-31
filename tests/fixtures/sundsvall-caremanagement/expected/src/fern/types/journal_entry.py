

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .journal_entry_status import JournalEntryStatus


class JournalEntry(UniversalBaseModel):
    """
    A journalanteckning (case-journal entry) attached to an errand
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandId"),
        pydantic.Field(alias="errandId", description="Errand id this journal entry belongs to"),
    ] = None
    """
    Errand id this journal entry belongs to
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Journal entry type (Lifecare 'Typ'/Journaltyp). A municipality-configured value; see the metadata catalogue for a provisional set.
    """

    heading: typing.Optional[str] = pydantic.Field(default=None)
    """
    Heading (Lifecare 'Rubrik')
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text body of the journal entry
    """

    entry_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="entryDateTime"),
        pydantic.Field(
            alias="entryDateTime",
            description="Documented date and time (Lifecare 'Datum'/'Tid'), distinct from the system created timestamp",
        ),
    ] = None
    """
    Documented date and time (Lifecare 'Datum'/'Tid'), distinct from the system created timestamp
    """

    status: typing.Optional[JournalEntryStatus] = pydantic.Field(default=None)
    """
    Write-protection status — WORKING is an editable working note, LOCKED is a finalised record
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
            description="User id of the last editor (Lifecare 'Ändrat av'); null until the entry has been edited",
        ),
    ] = None
    """
    User id of the last editor (Lifecare 'Ändrat av'); null until the entry has been edited
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last modified timestamp; null until the entry has been edited
    """

    locked_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lockedBy"),
        pydantic.Field(alias="lockedBy", description="User id of whoever locked the entry; null while WORKING"),
    ] = None
    """
    User id of whoever locked the entry; null while WORKING
    """

    locked: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when the entry was locked (became an upprättad handling); null while WORKING
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
