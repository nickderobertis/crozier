

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProposalProjectDetails(UniversalBaseModel):
    """
    A view of the Proposal + Projects for the UI
    """

    prsl_id: typing.Optional[str] = None
    prsl_version: typing.Optional[int] = None
    prj_id: typing.Optional[str] = None
    prj_version: typing.Optional[int] = None
    title: typing.Optional[str] = None
    prj_created_on: typing.Optional[dt.datetime] = None
    prj_created_by: typing.Optional[str] = None
    prj_last_modified_on: typing.Optional[dt.datetime] = None
    prj_last_modified_by: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
