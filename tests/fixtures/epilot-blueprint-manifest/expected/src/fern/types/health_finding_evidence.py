

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HealthFindingEvidence(UniversalBaseModel):
    """
    Check-specific evidence, e.g. the JSON path and referenced id of a broken reference.
    """

    path: typing.Optional[str] = None
    referenced_id: typing.Optional[str] = None
    referenced_type: typing.Optional[str] = None
    referenced_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable name or logical slug of the referenced source resource
    """

    referenced_lineage_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Logical source lineage identity of the referenced resource
    """

    expected_target_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Destination id that should have replaced the source reference
    """

    reference_kind: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable description of the exact field carrying the reference
    """

    operation: typing.Optional[str] = None
    rejection_reason: typing.Optional[str] = None
    error_message: typing.Optional[str] = None
    response_status: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
