

import typing

from .resource_links_value import ResourceLinksValue

ResourceLinks = typing.Dict[str, ResourceLinksValue]
"""
HAL-style hypermedia links. Each relation maps to a Link or an array of Links.
"""
