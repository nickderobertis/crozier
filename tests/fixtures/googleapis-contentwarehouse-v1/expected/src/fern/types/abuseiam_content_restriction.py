

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .abuseiam_verdict import AbuseiamVerdict


class AbuseiamContentRestriction(UniversalBaseModel):
    """
    Pair of Verdicts used for ProjectR age/geo gating. See http://go/projectr for more information.
    """

    admin_verdict: typing_extensions.Annotated[
        typing.Optional[typing.List[AbuseiamVerdict]],
        FieldMetadata(alias="adminVerdict"),
        pydantic.Field(alias="adminVerdict", description="Takedowns specified by admins via AbuseIAm"),
    ] = None
    """
    Takedowns specified by admins via AbuseIAm
    """

    user_verdict: typing_extensions.Annotated[
        typing.Optional[typing.List[AbuseiamVerdict]],
        FieldMetadata(alias="userVerdict"),
        pydantic.Field(alias="userVerdict", description="User-specified takedowns"),
    ] = None
    """
    User-specified takedowns
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(AbuseiamContentRestriction)
