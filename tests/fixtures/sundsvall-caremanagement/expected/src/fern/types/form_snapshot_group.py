

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class FormSnapshotGroup(UniversalBaseModel):
    """
    One repeated instance of a REPEATING_GROUP field — its nested fields, in render order.
    """

    fields: typing.Optional[typing.List["FormSnapshotField"]] = pydantic.Field(default=None)
    """
    The nested fields for this repeated instance, in render order
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .form_snapshot_field import FormSnapshotField

update_forward_refs(FormSnapshotGroup, FormSnapshotField=FormSnapshotField)
