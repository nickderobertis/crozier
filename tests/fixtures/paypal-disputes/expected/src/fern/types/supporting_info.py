

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .dispute_lifecycle_stage import DisputeLifecycleStage
from .supporting_info_definitions_document_list import SupportingInfoDefinitionsDocumentList
from .supporting_info_source import SupportingInfoSource


class SupportingInfo(UniversalBaseModel):
    """
    A merchant- or customer-submitted supporting information.
    """

    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Any supporting notes.
    """

    documents: typing.Optional[SupportingInfoDefinitionsDocumentList] = None
    source: typing.Optional[SupportingInfoSource] = pydantic.Field(default=None)
    """
    The source of the Information.
    """

    provided_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the information was received, in [Internet date and time format](http://tools.ietf.org/html/rfc3339#section-5.6).
    """

    dispute_life_cycle_stage: typing.Optional[DisputeLifecycleStage] = pydantic.Field(default=None)
    """
    The dispute life cycle stage for the supporting info.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
