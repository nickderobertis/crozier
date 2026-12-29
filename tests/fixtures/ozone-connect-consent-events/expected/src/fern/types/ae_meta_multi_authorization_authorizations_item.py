

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_meta_multi_authorization_authorizations_item_authorization_status import (
    AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus,
)


class AeMetaMultiAuthorizationAuthorizationsItem(UniversalBaseModel):
    """
    Authorizer
    """

    authorizer_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AuthorizerId"),
        pydantic.Field(alias="AuthorizerId", description="The Authorizer's Identifier"),
    ] = None
    """
    The Authorizer's Identifier
    """

    authorizer_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AuthorizerType"),
        pydantic.Field(
            alias="AuthorizerType", description="The Type of Authorizer. For example, Financial, Management, etc."
        ),
    ] = None
    """
    The Type of Authorizer. For example, Financial, Management, etc.
    """

    authorization_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="AuthorizationDate"),
        pydantic.Field(
            alias="AuthorizationDate",
            description="The DateTime of when the Authorization occurred. All dates in the JSON payloads are represented in ISO 8601 date-time format.  All date-time fields in responses must include the timezone. An example is below: 2023-04-05T10:43:07+00:00",
        ),
    ] = None
    """
    The DateTime of when the Authorization occurred. All dates in the JSON payloads are represented in ISO 8601 date-time format.  All date-time fields in responses must include the timezone. An example is below: 2023-04-05T10:43:07+00:00
    """

    authorization_status: typing_extensions.Annotated[
        typing.Optional[AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus],
        FieldMetadata(alias="AuthorizationStatus"),
        pydantic.Field(
            alias="AuthorizationStatus",
            description="The Status reflecting the Authorizer's final decision regarding the request",
        ),
    ] = None
    """
    The Status reflecting the Authorizer's final decision regarding the request
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
