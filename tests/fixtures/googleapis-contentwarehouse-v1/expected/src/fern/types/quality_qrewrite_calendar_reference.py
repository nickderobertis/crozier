

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .quality_qrewrite_contact_calendar_name import QualityQrewriteContactCalendarName
from .quality_qrewrite_family_calendar_alias import QualityQrewriteFamilyCalendarAlias
from .quality_qrewrite_primary_calendar_alias import QualityQrewritePrimaryCalendarAlias
from .quality_qrewrite_q_rewrite_account_aware_calendar_alias_wrapper import (
    QualityQrewriteQRewriteAccountAwareCalendarAliasWrapper,
)


class QualityQrewriteCalendarReference(UniversalBaseModel):
    calendar_alias: typing_extensions.Annotated[
        typing.Optional[QualityQrewriteQRewriteAccountAwareCalendarAliasWrapper],
        FieldMetadata(alias="calendarAlias"),
        pydantic.Field(alias="calendarAlias"),
    ] = None
    contact_calendar_name: typing_extensions.Annotated[
        typing.Optional[QualityQrewriteContactCalendarName],
        FieldMetadata(alias="contactCalendarName"),
        pydantic.Field(alias="contactCalendarName"),
    ] = None
    family_calendar_alias: typing_extensions.Annotated[
        typing.Optional[QualityQrewriteFamilyCalendarAlias],
        FieldMetadata(alias="familyCalendarAlias"),
        pydantic.Field(alias="familyCalendarAlias"),
    ] = None
    primary_calendar_alias: typing_extensions.Annotated[
        typing.Optional[QualityQrewritePrimaryCalendarAlias],
        FieldMetadata(alias="primaryCalendarAlias"),
        pydantic.Field(alias="primaryCalendarAlias"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(QualityQrewriteCalendarReference)
