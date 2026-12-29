

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SourceInfoOut(UniversalBaseModel):
    arrays: typing.Dict[str, typing.Dict[str, typing.Any]]
    columns: typing.List[str]
    kind: str
    legacy_files: typing.List[str]
    n_rows: typing.Optional[int] = None
    path: str
    preview: typing.List[typing.Dict[str, float]]
    problems: typing.List[str]
    suggested_mapping: typing.Dict[str, str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
