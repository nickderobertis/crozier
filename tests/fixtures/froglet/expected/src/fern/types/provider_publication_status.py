

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_publication_status_status import ProviderPublicationStatusStatus


class ProviderPublicationStatus(UniversalBaseModel):
    service_id: str
    status: ProviderPublicationStatusStatus = pydantic.Field()
    """
    `active` exposes `selected_revision_hash`; `paused` and `unpublished` retain the selected rollback target but remove the offer from the active projection.
    """

    active_revision_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exact active revision, or null unless status is active.
    """

    selected_revision_hash: str = pydantic.Field()
    """
    Revision selected for resume or explicit lifecycle operations.
    """

    activation_token: str = pydantic.Field()
    """
    Opaque compare-and-swap token for the current activation instance. It changes on every real publish, resume, or rollback activation and is preserved by idempotent calls, pause, and unpublish.
    """

    revision_count: int
    created_at: int
    updated_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
