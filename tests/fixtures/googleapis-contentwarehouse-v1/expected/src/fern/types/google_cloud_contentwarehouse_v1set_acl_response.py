

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_contentwarehouse_v1response_metadata import GoogleCloudContentwarehouseV1ResponseMetadata
from .google_iam_v1policy import GoogleIamV1Policy


class GoogleCloudContentwarehouseV1SetAclResponse(UniversalBaseModel):
    """
    Response message for DocumentService.SetAcl.
    """

    metadata: typing.Optional[GoogleCloudContentwarehouseV1ResponseMetadata] = pydantic.Field(default=None)
    """
    Additional information for the API invocation, such as the request tracking id.
    """

    policy: typing.Optional[GoogleIamV1Policy] = pydantic.Field(default=None)
    """
    The policy will be attached to a resource (e.g. projecct, document).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
