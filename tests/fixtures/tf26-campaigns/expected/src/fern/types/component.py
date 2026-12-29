

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Component(UniversalBaseModel):
    """
    One tile on a dashboard.

    `type` names a component in the frontend catalog; `props` is whatever that
    component takes. Unvalidated on purpose -- the catalog lives in TypeScript,
    and duplicating each component's prop schema in Python would guarantee the
    two drift. The frontend renders an unknown type as a visible placeholder.
    """

    type: str
    props: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
