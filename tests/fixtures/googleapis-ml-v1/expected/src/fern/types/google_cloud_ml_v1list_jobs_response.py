

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1job import GoogleCloudMlV1Job


class GoogleCloudMlV1ListJobsResponse(UniversalBaseModel):
    """
    Response message for the ListJobs method.
    """

    jobs: typing.Optional[typing.List[GoogleCloudMlV1Job]] = pydantic.Field(default=None)
    """
    The list of jobs.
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
