

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aws_regions import AwsRegions


class AwsProviderSettings(UniversalBaseModel):
    region: typing.Optional[AwsRegions] = None
    bucket: typing.Optional[str] = None
    support_bucket: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="supportBucket"), pydantic.Field(alias="supportBucket")
    ] = None
    account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")
    ] = None
    vpc_cidr: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="vpcCidr"), pydantic.Field(alias="vpcCidr")
    ] = None
    vpc_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="vpcId"), pydantic.Field(alias="vpcId")
    ] = None
    stack_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stackId"), pydantic.Field(alias="stackId")
    ] = None
    private_subnets: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="privateSubnets"), pydantic.Field(alias="privateSubnets")
    ] = None
    availability_zone: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="availabilityZone"),
        pydantic.Field(alias="availabilityZone"),
    ] = None
    az_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="azCount"), pydantic.Field(alias="azCount")
    ] = None
    last_rotated: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastRotated"), pydantic.Field(alias="lastRotated")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
