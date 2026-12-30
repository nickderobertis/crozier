

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .field_change import FieldChange


class VersionMeta(UniversalBaseModel):
    """
    One entry of an event's version timeline.
    """

    version: str = pydantic.Field()
    """
    MAJOR.MINOR version label.
    """

    released_at: str = pydantic.Field()
    """
    ISO 8601 release timestamp.
    """

    change_summary: str = pydantic.Field()
    """
    Required one-liner describing what changed in this version (≤280 chars).
    """

    change_notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional longer-form prose (markdown).
    """

    changes: typing.List[FieldChange] = pydantic.Field()
    """
    Hand-authored list of field-level changes from the previous version. Empty for v1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
