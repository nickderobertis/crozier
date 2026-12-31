

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.uniqueness_criteria import UniquenessCriteria


class ListUniquenessCriteriaResponse(UniversalBaseModel):
    results: typing.Optional[typing.List[UniquenessCriteria]] = None
    defaults: typing.Optional[typing.Dict[str, typing.List[str]]] = pydantic.Field(default=None)
    """
    Built-in default uniqueness fields per resource type, as used by
    the install engines when no custom criteria are configured.
    """

    readonly_types: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Resource types whose criteria are fixed by epilot and cannot be
    customized (writes are rejected). Shown read-only in the UI.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
