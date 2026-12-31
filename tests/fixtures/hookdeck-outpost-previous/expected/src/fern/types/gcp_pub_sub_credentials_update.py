

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GcpPubSubCredentialsUpdate(UniversalBaseModel):
    """
    Partial GCP Pub/Sub credentials for PATCH updates (RFC 7396 merge-patch).
    """

    service_account_json: typing.Optional[str] = pydantic.Field(default=None)
    """
    Service account key JSON. The entire JSON key file content as a string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
