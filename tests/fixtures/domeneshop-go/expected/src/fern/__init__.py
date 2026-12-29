



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        A,
        AType,
        Aaaa,
        AaaaType,
        BaseRecord,
        Cname,
        CnameType,
        DnsRecord,
        Domain,
        DomainServices,
        DomainServicesWebhotel,
        DomainStatus,
        DomainsDomainIdDnsPost201Response,
        HttpForward,
        Invoice,
        InvoiceCurrency,
        InvoiceStatus,
        InvoiceType,
        Mx,
        MxType,
        Srv,
        SrvType,
        Tlsa,
        TlsaType,
        Txt,
        TxtType,
    )
    from .errors import BadRequestError, ConflictError, NotFoundError, PreconditionFailedError
    from . import ddns, dns, domains, forwards, invoices
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .invoices import GetInvoicesRequestStatus
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "A": ".types",
    "AType": ".types",
    "Aaaa": ".types",
    "AaaaType": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "BaseRecord": ".types",
    "Cname": ".types",
    "CnameType": ".types",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DnsRecord": ".types",
    "Domain": ".types",
    "DomainServices": ".types",
    "DomainServicesWebhotel": ".types",
    "DomainStatus": ".types",
    "DomainsDomainIdDnsPost201Response": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetInvoicesRequestStatus": ".invoices",
    "HttpForward": ".types",
    "Invoice": ".types",
    "InvoiceCurrency": ".types",
    "InvoiceStatus": ".types",
    "InvoiceType": ".types",
    "Mx": ".types",
    "MxType": ".types",
    "NotFoundError": ".errors",
    "PreconditionFailedError": ".errors",
    "Srv": ".types",
    "SrvType": ".types",
    "Tlsa": ".types",
    "TlsaType": ".types",
    "Txt": ".types",
    "TxtType": ".types",
    "__version__": ".version",
    "ddns": ".ddns",
    "dns": ".dns",
    "domains": ".domains",
    "forwards": ".forwards",
    "invoices": ".invoices",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "A",
    "AType",
    "Aaaa",
    "AaaaType",
    "AsyncFernApi",
    "BadRequestError",
    "BaseRecord",
    "Cname",
    "CnameType",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DnsRecord",
    "Domain",
    "DomainServices",
    "DomainServicesWebhotel",
    "DomainStatus",
    "DomainsDomainIdDnsPost201Response",
    "FernApi",
    "FernApiEnvironment",
    "GetInvoicesRequestStatus",
    "HttpForward",
    "Invoice",
    "InvoiceCurrency",
    "InvoiceStatus",
    "InvoiceType",
    "Mx",
    "MxType",
    "NotFoundError",
    "PreconditionFailedError",
    "Srv",
    "SrvType",
    "Tlsa",
    "TlsaType",
    "Txt",
    "TxtType",
    "__version__",
    "ddns",
    "dns",
    "domains",
    "forwards",
    "invoices",
]
