

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mediation_info import MediationInfo


class MediationList(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of mediation sequences returned.
    """

    list_: typing_extensions.Annotated[
        typing.Optional[typing.List[MediationInfo]], FieldMetadata(alias="list"), pydantic.Field(alias="list")
    ] = None
    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to the next subset of sequences qualified.
    Empty if no more sequences are to be returned.
    """

    previous: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to the previous subset of sequences qualified.
    Empty if current subset is the first subset returned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
