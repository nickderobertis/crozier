

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .focus_backend_contact_detail_hash_type import FocusBackendContactDetailHashType


class FocusBackendContactDetailHash(UniversalBaseModel):
    """
    http://go/contact-detail-hash.
    """

    type: typing.Optional[FocusBackendContactDetailHashType] = None
    value: typing.Optional[int] = pydantic.Field(default=None)
    """
    The hash here will be a 16-bit weak hash to avoid reverse engineering for decoding the actual contact detail. The hash value is computed by the fingerprint of the raw contact detail mod 2^16.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
