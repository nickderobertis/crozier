

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class FormSnapshotSection(UniversalBaseModel):
    """
    A section of the form as it was rendered.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A stable section id
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The section title the applicant saw
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The section-level description / info text, if any
    """

    visible: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the section was visible to the applicant
    """

    fields: typing.Optional[typing.List["FormSnapshotField"]] = pydantic.Field(default=None)
    """
    The fields in the section, in render order
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .form_snapshot_field import FormSnapshotField
from .form_snapshot_group import FormSnapshotGroup

update_forward_refs(FormSnapshotSection, FormSnapshotField=FormSnapshotField, FormSnapshotGroup=FormSnapshotGroup)
