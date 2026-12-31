

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .permit_status import PermitStatus


class Permit(UniversalBaseModel):
    """
    An issued permit with a validity period, conditions and status.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique id
    """

    permit_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="permitType"),
        pydantic.Field(alias="permitType", description="The type of permit (namespace-defined)"),
    ] = None
    """
    The type of permit (namespace-defined)
    """

    valid_from: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="validFrom"),
        pydantic.Field(alias="validFrom", description="Valid from (decision date). Defaults to today when omitted."),
    ] = None
    """
    Valid from (decision date). Defaults to today when omitted.
    """

    valid_until: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="validUntil"),
        pydantic.Field(alias="validUntil", description="Valid until and including. Open-ended when omitted."),
    ] = None
    """
    Valid until and including. Open-ended when omitted.
    """

    conditions: typing.Optional[str] = pydantic.Field(default=None)
    """
    Conditions for the permit
    """

    status: typing.Optional[PermitStatus] = pydantic.Field(default=None)
    """
    Status
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Created
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Modified
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
