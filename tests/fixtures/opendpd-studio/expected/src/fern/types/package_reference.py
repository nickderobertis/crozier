

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .package_reference_role import PackageReferenceRole


class PackageReference(UniversalBaseModel):
    """
    Another run this one depends on (PA surrogate, DPD model); it always travels under refs/ with its checkpoint.
    """

    checkpoint_sha256: str
    role: PackageReferenceRole
    run_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
