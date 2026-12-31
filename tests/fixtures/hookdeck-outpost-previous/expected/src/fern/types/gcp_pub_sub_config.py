

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GcpPubSubConfig(UniversalBaseModel):
    project_id: str = pydantic.Field()
    """
    The GCP project ID.
    """

    topic: str = pydantic.Field()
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
