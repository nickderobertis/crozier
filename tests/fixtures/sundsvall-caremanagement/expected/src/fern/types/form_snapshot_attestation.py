

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .form_snapshot_answer import FormSnapshotAnswer


class FormSnapshotAttestation(UniversalBaseModel):
    """
    The attestation the applicant accepted at submission.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The attestation text the applicant accepted
    """

    answer: typing.Optional[FormSnapshotAnswer] = pydantic.Field(default=None)
    """
    The answer given to the attestation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
