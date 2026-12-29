

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_meta_multi_authorization_authorizations_item import AeMetaMultiAuthorizationAuthorizationsItem


class AeMetaMultiAuthorization(UniversalBaseModel):
    """
    Meta Data with Multi-Authorization relevant to the payload.
    For a payment, it represents any Authorizers within the financial institution domain that are involved in approving the payment request.
    """

    total_required: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="TotalRequired"),
        pydantic.Field(
            alias="TotalRequired", description="The total number of Authorizers required to process the request"
        ),
    ] = None
    """
    The total number of Authorizers required to process the request
    """

    authorizations: typing_extensions.Annotated[
        typing.Optional[typing.List[AeMetaMultiAuthorizationAuthorizationsItem]],
        FieldMetadata(alias="Authorizations"),
        pydantic.Field(alias="Authorizations"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
