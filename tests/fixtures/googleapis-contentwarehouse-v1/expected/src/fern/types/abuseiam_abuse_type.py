

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_abuse_type_id import AbuseiamAbuseTypeId


class AbuseiamAbuseType(UniversalBaseModel):
    id: typing.Optional[AbuseiamAbuseTypeId] = None
    subtype: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client specific subtype of abuse that is too specific to belong in the above enumeration. For example, some client may want to differentiate nudity from graphic sex, but both are PORNOGRAPHY.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
