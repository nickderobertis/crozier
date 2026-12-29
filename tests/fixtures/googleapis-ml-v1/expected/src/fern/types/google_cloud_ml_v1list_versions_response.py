

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1version import GoogleCloudMlV1Version


class GoogleCloudMlV1ListVersionsResponse(UniversalBaseModel):
    """
    Response message for the ListVersions method.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="Optional. Pass this token as the `page_token` field of the request for a subsequent call.",
        ),
    ] = None
    """
    Optional. Pass this token as the `page_token` field of the request for a subsequent call.
    """

    versions: typing.Optional[typing.List[GoogleCloudMlV1Version]] = pydantic.Field(default=None)
    """
    The list of versions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
