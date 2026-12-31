

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .caller_identity import CallerIdentity


class BlueprintNote(UniversalBaseModel):
    """
    A single internal note on a blueprint.
    """

    id: str = pydantic.Field()
    """
    Server-generated note id.
    """

    text: str = pydantic.Field()
    """
    Plain-text note body.
    """

    created_at: dt.datetime
    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Set the first time the note text is edited.
    """

    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
