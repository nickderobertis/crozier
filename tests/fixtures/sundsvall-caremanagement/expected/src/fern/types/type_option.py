

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .type_option_group import TypeOptionGroup


class TypeOption(UniversalBaseModel):
    """
    A selectable financial assistance income/cost type — the payload code plus its Mina-sidor + Lifecare labels, form group and citizen flag.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type code, as stored on the payload (incomeType / costType)
    """

    external_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalDisplayName"),
        pydantic.Field(
            alias="externalDisplayName",
            description="The citizen Mina-sidor label; null for caseworker-only types not on the citizen form",
        ),
    ] = None
    """
    The citizen Mina-sidor label; null for caseworker-only types not on the citizen form
    """

    internal_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="internalDisplayName"),
        pydantic.Field(
            alias="internalDisplayName",
            description="The matching Lifecare caseworker dropdown label, or null when there is no Lifecare counterpart",
        ),
    ] = None
    """
    The matching Lifecare caseworker dropdown label, or null when there is no Lifecare counterpart
    """

    group: typing.Optional[TypeOptionGroup] = pydantic.Field(default=None)
    """
    Stable code for the Mina-sidor form section the type is shown under; null for income
    """

    citizen_reportable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="citizenReportable"),
        pydantic.Field(
            alias="citizenReportable", description="Whether the type is offered on the citizen Mina-sidor form"
        ),
    ] = None
    """
    Whether the type is offered on the citizen Mina-sidor form
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
