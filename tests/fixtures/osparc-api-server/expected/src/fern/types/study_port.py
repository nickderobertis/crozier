

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .study_port_kind import StudyPortKind


class StudyPort(UniversalBaseModel):
    key: str = pydantic.Field()
    """
    port identifier name.Corresponds to the UUID of the parameter/probe node in the study
    """

    kind: StudyPortKind
    content_schema: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    jsonschema for the port's value. SEE https://json-schema.org
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
