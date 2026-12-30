

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ValetudoUpdaterApprovalPendingState(UniversalBaseModel):
    class_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="__class"), pydantic.Field(alias="__class")
    ] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None
    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this state was entered
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The valetudo version to be installed
    """

    release_timestamp: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="releaseTimestamp"),
        pydantic.Field(alias="releaseTimestamp", description="The release date as found in the manifest"),
    ] = None
    """
    The release date as found in the manifest
    """

    changelog: typing.Optional[str] = pydantic.Field(default=None)
    """
    The changelog as provided by the github api. Github flavoured Markdown
    """

    download_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="downloadUrl"),
        pydantic.Field(alias="downloadUrl", description="The url from which the binary will be downloaded from"),
    ] = None
    """
    The url from which the binary will be downloaded from
    """

    expected_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expectedHash"),
        pydantic.Field(alias="expectedHash", description="The expected sha256sum of the downloaded binary"),
    ] = None
    """
    The expected sha256sum of the downloaded binary
    """

    download_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="downloadPath"),
        pydantic.Field(alias="downloadPath", description="The path the new binary is downloaded to"),
    ] = None
    """
    The path the new binary is downloaded to
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
