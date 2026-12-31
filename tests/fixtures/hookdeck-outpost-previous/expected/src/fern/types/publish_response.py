

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PublishResponse(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The ID of the event that was accepted for publishing. This will be the ID provided in the request's `id` field if present, otherwise it's a server-generated ID.
    """

    duplicate: bool = pydantic.Field()
    """
    Whether this event was already processed (idempotency hit). If true, the event was not queued again.
    """

    destination_ids: typing.List[str] = pydantic.Field()
    """
    The IDs of destinations that matched this event. Empty array if no destinations matched.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
