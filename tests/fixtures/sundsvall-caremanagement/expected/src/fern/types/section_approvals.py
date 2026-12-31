

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .section_approval import SectionApproval


class SectionApprovals(UniversalBaseModel):
    """
    The caseworker approval state of the three financial assistance view sections (calculation, payment, decision).
    """

    calculation: typing.Optional[SectionApproval] = pydantic.Field(default=None)
    """
    Approval of the calculation (calculation) section
    """

    payment: typing.Optional[SectionApproval] = pydantic.Field(default=None)
    """
    Approval of the payment (payment) section
    """

    decision: typing.Optional[SectionApproval] = pydantic.Field(default=None)
    """
    Approval of the decision (decision) section
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
