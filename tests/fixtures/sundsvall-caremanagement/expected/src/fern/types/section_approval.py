

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .section_approval_section import SectionApprovalSection


class SectionApproval(UniversalBaseModel):
    """
    A caseworker's approval of one section of the financial assistance view (calculation / payment / decision).
    """

    section: typing.Optional[SectionApprovalSection] = pydantic.Field(default=None)
    """
    The section this approval concerns
    """

    approved: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the section has been verified as approved by a caseworker
    """

    approved_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="approvedBy"),
        pydantic.Field(
            alias="approvedBy", description="The caseworker who approved the section (null while not approved)"
        ),
    ] = None
    """
    The caseworker who approved the section (null while not approved)
    """

    approved_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="approvedAt"),
        pydantic.Field(alias="approvedAt", description="When the section was approved (null while not approved)"),
    ] = None
    """
    When the section was approved (null while not approved)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
