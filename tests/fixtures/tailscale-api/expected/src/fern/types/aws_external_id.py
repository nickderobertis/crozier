

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AwsExternalId(UniversalBaseModel):
    """
    An external ID for use in authenticating to AWS using role-based authentication.
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(
            alias="externalId",
            description="The external id that Tailscale will supply to AWS when authenticating using role-based authentication.",
        ),
    ] = None
    """
    The external id that Tailscale will supply to AWS when authenticating using role-based authentication.
    """

    tailscale_aws_account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tailscaleAwsAccountId"),
        pydantic.Field(
            alias="tailscaleAwsAccountId",
            description="The AWS account id that Tailscale will supply to AWS when authenticating using role-based authentication.",
        ),
    ] = None
    """
    The AWS account id that Tailscale will supply to AWS when authenticating using role-based authentication.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
