

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GcpPubSubConfigUpdate(UniversalBaseModel):
    """
    Partial GCP Pub/Sub config for PATCH updates (RFC 7396 merge-patch).
    """

    project_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The GCP project ID.
    """

    topic: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Pub/Sub topic name.
    """

    endpoint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Custom endpoint URL (e.g., localhost:8085 for emulator).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
