

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_spec import JobSpec
from .master_profile import MasterProfile
from .tailored_cv import TailoredCv


class RenderBundle(UniversalBaseModel):
    """
    The `{master, cv}` the renderer needs (dates/company resolve off master), plus the stored
    `jobSpec` this CV was tailored to (None for a keyless draft). The client uses `jobSpec` for the
    posting drawer + Gatekeeper present/met derivation — NOT a render/provenance input (invariant 2;
    the renderer ignores it).
    """

    cv: TailoredCv
    job_spec: typing_extensions.Annotated[
        typing.Optional[JobSpec], FieldMetadata(alias="jobSpec"), pydantic.Field(alias="jobSpec")
    ] = None
    master: MasterProfile

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
