

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EmbeddingProgress(UniversalBaseModel):
    context_failed: typing.Optional[int] = None
    context_pending: typing.Optional[int] = None
    copied: typing.Optional[int] = None
    delayed: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current source rows undergoing service recovery.
    """

    deleted: typing.Optional[int] = None
    embedded_rows: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current source rows with completed embeddings, counted once per row.
    """

    failed: typing.Optional[int] = None
    generated: typing.Optional[int] = None
    input_tokens: typing.Optional[int] = None
    next_retry_at: typing.Optional[dt.datetime] = None
    pending: typing.Optional[int] = None
    pending_rows: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current source rows queued or processing, excluding deleted and empty-text rows.
    """

    processing: typing.Optional[int] = None
    recovering: typing.Optional[int] = pydantic.Field(default=None)
    """
    Pending jobs whose worker lease expired.
    """

    retrying: typing.Optional[int] = pydantic.Field(default=None)
    """
    Pending jobs delayed until their retry time.
    """

    uncertain: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
