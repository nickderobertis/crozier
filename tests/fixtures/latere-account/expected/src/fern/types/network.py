

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .network_managed_by import NetworkManagedBy
from .network_mode import NetworkMode


class Network(UniversalBaseModel):
    """
    Which sites a session's machine may reach in the context. The setting applies to every session in the context: the session joins its agent's own hosts, its secrets' hosts and its repositories' hosts to it whatever the mode.
    """

    domains: typing.List[str] = pydantic.Field()
    """
    The sites added, lower-cased and sorted.
    """

    editable: bool = pydantic.Field()
    """
    Whether the caller may change the setting: always in the personal context, and as an owner or admin in an organization's.
    """

    managed_by: NetworkManagedBy = pydantic.Field()
    """
    `you` in the personal context; `organization` in an organization's.
    """

    max_domains: int = pydantic.Field()
    """
    The most sites the context holds.
    """

    mode: NetworkMode = pydantic.Field()
    """
    `listed`: only the sites in `domains`. `package_managers`: the package managers and the sites. `ask`: any site, asking the person attending the session at its first contact with a site outside the package managers and the sites; a session nobody attends records a block instead. `open`: any site, without asking. A person's default is `ask`, an organization's `listed`.
    """

    modes: typing.List[str] = pydantic.Field()
    """
    The settings the context's plan allows, narrowest first.
    """

    package_managers: typing.List[str] = pydantic.Field()
    """
    The registries `package_managers` and `ask` reach.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
