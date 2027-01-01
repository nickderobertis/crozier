

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .warning_status import WarningStatus
from .warning_type import WarningType


class Warning(UniversalBaseModel):
    """
    A financial assistance income warning the caseworker can acknowledge or close.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The warning id
    """

    type: typing.Optional[WarningType] = pydantic.Field(default=None)
    """
    The warning type (machine code; use typeDisplayName for the label)
    """

    type_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeDisplayName"),
        pydantic.Field(alias="typeDisplayName", description="Swedish display name for the warning type"),
    ] = None
    """
    Swedish display name for the warning type
    """

    source_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceKey"),
        pydantic.Field(
            alias="sourceKey",
            description="A stable key for the income the warning concerns (benefit/incomeType) — the dedup key",
        ),
    ] = None
    """
    A stable key for the income the warning concerns (benefit/incomeType) — the dedup key
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable warning text (Swedish)
    """

    status: typing.Optional[WarningStatus] = pydantic.Field(default=None)
    """
    The warning status (machine code; use statusDisplayName for the label)
    """

    status_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="statusDisplayName"),
        pydantic.Field(alias="statusDisplayName", description="Swedish display name for the warning status"),
    ] = None
    """
    Swedish display name for the warning status
    """

    auto_resolved: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoResolved"),
        pydantic.Field(
            alias="autoResolved",
            description="Whether the warning was closed automatically (its cause resolved) rather than by a caseworker",
        ),
    ] = None
    """
    Whether the warning was closed automatically (its cause resolved) rather than by a caseworker
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the warning was created
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the warning was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
