

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_data_docinfo_woodwing_item_metadata import OceanDataDocinfoWoodwingItemMetadata


class OceanDocTagMagazineSpecific(UniversalBaseModel):
    """
    Magazine-specific fields. See https://www.corp.google.com/eng/designdocs/scanning/magazines/designdoc.html for magazine design doc.
    """

    display_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayDate"),
        pydantic.Field(
            alias="displayDate",
            description='A human-readable date for display in the UI. Unlike "publication_date_" above, this should not be parsed into structured data, but should only be displayed as is.',
        ),
    ] = None
    """
    A human-readable date for display in the UI. Unlike "publication_date_" above, this should not be parsed into structured data, but should only be displayed as is.
    """

    issue_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="issueDescription"),
        pydantic.Field(
            alias="issueDescription",
            description="Description specific to a magazine issue, such as featured articles and article summaries.",
        ),
    ] = None
    """
    Description specific to a magazine issue, such as featured articles and article summaries.
    """

    issue_end: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="issueEnd"), pydantic.Field(alias="issueEnd")
    ] = None
    issue_start: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="issueStart"), pydantic.Field(alias="issueStart")
    ] = None
    item: typing.Optional[typing.List[OceanDataDocinfoWoodwingItemMetadata]] = pydantic.Field(default=None)
    """
    Items within a magazine issue.
    """

    other_numbering_end: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="otherNumberingEnd"), pydantic.Field(alias="otherNumberingEnd")
    ] = None
    other_numbering_schema: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="otherNumberingSchema"),
        pydantic.Field(
            alias="otherNumberingSchema",
            description="NOTE: These should to be values from MetadataNumberingSchema; when this becomes a proto2, we can use MetadataEnums values.",
        ),
    ] = None
    """
    NOTE: These should to be values from MetadataNumberingSchema; when this becomes a proto2, we can use MetadataEnums values.
    """

    other_numbering_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="otherNumberingStart"),
        pydantic.Field(alias="otherNumberingStart", description="For season or quarter dates."),
    ] = None
    """
    For season or quarter dates.
    """

    page_to_item: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="pageToItem"),
        pydantic.Field(
            alias="pageToItem", description='For each page of a magazine, maps to the item index of "item".'
        ),
    ] = None
    """
    For each page of a magazine, maps to the item index of "item".
    """

    publication_date_end: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicationDateEnd"), pydantic.Field(alias="publicationDateEnd")
    ] = None
    publication_date_start: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicationDateStart"), pydantic.Field(alias="publicationDateStart")
    ] = None
    serial_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serialTitle"),
        pydantic.Field(
            alias="serialTitle",
            description="This is used to render the metadata line of the snippet and should be present in all magazine documents.",
        ),
    ] = None
    """
    This is used to render the metadata line of the snippet and should be present in all magazine documents.
    """

    serial_volumeid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serialVolumeid"), pydantic.Field(alias="serialVolumeid")
    ] = None
    volume: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
