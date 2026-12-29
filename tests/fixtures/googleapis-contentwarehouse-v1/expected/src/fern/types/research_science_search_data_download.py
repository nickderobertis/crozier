

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_science_search_data_download_file_format_class import ResearchScienceSearchDataDownloadFileFormatClass
from .research_science_search_data_size import ResearchScienceSearchDataSize


class ResearchScienceSearchDataDownload(UniversalBaseModel):
    """
    The dataset in downloadable form. There can be multiple data download entries for different file types. Next ID: 6
    """

    content_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentSize"),
        pydantic.Field(
            alias="contentSize", description="Size of the download, as a string from the provider. May include units."
        ),
    ] = None
    """
    Size of the download, as a string from the provider. May include units.
    """

    download_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="downloadUrl"),
        pydantic.Field(alias="downloadUrl", description="URL for downloading the data"),
    ] = None
    """
    URL for downloading the data
    """

    file_format: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileFormat"),
        pydantic.Field(alias="fileFormat", description="File format at the link (ASCII, CSV, etc.)"),
    ] = None
    """
    File format at the link (ASCII, CSV, etc.)
    """

    file_format_class: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDataDownloadFileFormatClass],
        FieldMetadata(alias="fileFormatClass"),
        pydantic.Field(
            alias="fileFormatClass", description="Pragmatic classification of file formats - for filtering purposes"
        ),
    ] = None
    """
    Pragmatic classification of file formats - for filtering purposes
    """

    parsed_content_size: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchDataSize],
        FieldMetadata(alias="parsedContentSize"),
        pydantic.Field(alias="parsedContentSize", description="Parsed content size"),
    ] = None
    """
    Parsed content size
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
