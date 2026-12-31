

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .form_snapshot_notice_level import FormSnapshotNoticeLevel


class FormSnapshotNotice(UniversalBaseModel):
    """
    An info / warning / error notice shown to the applicant.
    """

    level: typing.Optional[FormSnapshotNoticeLevel] = pydantic.Field(default=None)
    """
    The notice level
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The notice text the applicant saw
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
