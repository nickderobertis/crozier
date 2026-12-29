

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .app_details_array import AppDetailsArray
from .aws_principal_model import AwsPrincipalModel
from .cloud_trail_details_model import CloudTrailDetailsModel
from .s3details_model import S3DetailsModel


class ExtendedAwsPrincipalModel(AwsPrincipalModel):
    inline_policies: typing.List[typing.Dict[str, typing.Any]]
    assume_role_policy_document: typing.Optional[typing.Dict[str, typing.Any]] = None
    cloudtrail_details: typing.Optional[CloudTrailDetailsModel] = None
    s3details: typing_extensions.Annotated[
        typing.Optional[S3DetailsModel], FieldMetadata(alias="s3_details"), pydantic.Field(alias="s3_details")
    ] = None
    apps: typing.Optional[AppDetailsArray] = None
    managed_policies: typing.List[typing.Dict[str, typing.Any]]
    permissions_boundary: typing.Optional[typing.Dict[str, typing.Any]] = None
    tags: typing.List[typing.Dict[str, typing.Any]]
    config_timeline_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    A link to the role's AWS Config Timeline
    """

    templated: typing.Optional[bool] = None
    template_link: typing.Optional[str] = None
    created_time: typing.Optional[str] = None
    updated_time: typing.Optional[str] = None
    last_used_time: typing.Optional[str] = None
    description: typing.Optional[str] = None
    owner: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string depicting the owning user or group for a given AWS principal. Typically determined by one or
    more tags on the principal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
