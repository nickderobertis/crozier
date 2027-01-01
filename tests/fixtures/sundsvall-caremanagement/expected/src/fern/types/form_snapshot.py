

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .form_snapshot_attestation import FormSnapshotAttestation
from .form_snapshot_section import FormSnapshotSection


class FormSnapshot(UniversalBaseModel):
    """
    Self-describing snapshot of the form as it was rendered and answered.
    """

    schema_version: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="schemaVersion"),
        pydantic.Field(alias="schemaVersion", description="The snapshot envelope contract version (server-owned)"),
    ]
    """
    The snapshot envelope contract version (server-owned)
    """

    form_definition_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formDefinitionVersion"),
        pydantic.Field(
            alias="formDefinitionVersion",
            description="The frontend form / i18n bundle version that produced this snapshot",
        ),
    ] = None
    """
    The frontend form / i18n bundle version that produced this snapshot
    """

    type_slug: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeSlug"),
        pydantic.Field(alias="typeSlug", description="The errand type slug the form belongs to"),
    ] = None
    """
    The errand type slug the form belongs to
    """

    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The locale the form was rendered in
    """

    captured_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="capturedAt"),
        pydantic.Field(alias="capturedAt", description="When the form was rendered/submitted, per the client clock"),
    ] = None
    """
    When the form was rendered/submitted, per the client clock
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The form title the applicant saw
    """

    sections: typing.List[FormSnapshotSection] = pydantic.Field()
    """
    The sections of the form, in render order
    """

    attestation: typing.Optional[FormSnapshotAttestation] = pydantic.Field(default=None)
    """
    The attestation the applicant accepted, if any
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(FormSnapshot)
