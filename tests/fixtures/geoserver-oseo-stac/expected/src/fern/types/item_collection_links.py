

import typing

from .link import Link

ItemCollectionLinks = typing.List[Link]
"""
An array of links. Can be used for pagination, e.g. by providing a link with the `next` relation type.
"""
