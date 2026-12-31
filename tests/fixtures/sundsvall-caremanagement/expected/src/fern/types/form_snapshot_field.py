

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .form_snapshot_answer import FormSnapshotAnswer
from .form_snapshot_field_input_type import FormSnapshotFieldInputType
from .form_snapshot_notice import FormSnapshotNotice
from .form_snapshot_option import FormSnapshotOption


class FormSnapshotField(UniversalBaseModel):
    """
    A single form field as it was rendered and answered.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The field name (matches the typed application data field)
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The field label the applicant saw
    """

    input_type: typing_extensions.Annotated[
        typing.Optional[FormSnapshotFieldInputType],
        FieldMetadata(alias="inputType"),
        pydantic.Field(alias="inputType", description="The input kind as rendered"),
    ] = None
    """
    The input kind as rendered
    """

    help_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="helpText"),
        pydantic.Field(alias="helpText", description="The help text shown for the field, if any"),
    ] = None
    """
    The help text shown for the field, if any
    """

    info_texts: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="infoTexts"),
        pydantic.Field(alias="infoTexts", description="Info texts shown for the field, in order"),
    ] = None
    """
    Info texts shown for the field, in order
    """

    notices: typing.Optional[typing.List[FormSnapshotNotice]] = pydantic.Field(default=None)
    """
    Info / warning / error notices rendered for the field, in order
    """

    options: typing.Optional[typing.List[FormSnapshotOption]] = pydantic.Field(default=None)
    """
    All options as presented (for RADIO/CHECKBOX/SELECT), in order
    """

    answer: typing.Optional[FormSnapshotAnswer] = pydantic.Field(default=None)
    """
    The answer given, when the field has a single answer
    """

    items: typing.Optional[typing.List["FormSnapshotGroup"]] = pydantic.Field(default=None)
    """
    For REPEATING_GROUP fields, one entry per repeated instance
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the field was required as rendered
    """

    visible: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the field was visible to the applicant
    """

    condition: typing.Optional[str] = pydantic.Field(default=None)
    """
    The visibility rule that was active, human-readable
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .form_snapshot_group import FormSnapshotGroup

update_forward_refs(FormSnapshotField, FormSnapshotGroup=FormSnapshotGroup)
