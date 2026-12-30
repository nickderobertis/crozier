

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PresetSubmissionModel(UniversalBaseModel):
    id: str
    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hub provider for the router route. Omitted when the submission names a reviewed endpoint connection.
    """

    connection: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reviewed endpoint connection named explicitly by the submission. Omitted for the router route.
    """

    model_api: typing.Optional[str] = pydantic.Field(default=None)
    """
    Native Harbor agent argument value that selects the wire API style at the reviewed endpoint connection.
    """

    reasoning_effort: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
