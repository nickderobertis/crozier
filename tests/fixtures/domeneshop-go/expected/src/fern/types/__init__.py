



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .a import A
    from .a_type import AType
    from .aaaa import Aaaa
    from .aaaa_type import AaaaType
    from .base_record import BaseRecord
    from .cname import Cname
    from .cname_type import CnameType
    from .dns_record import DnsRecord
    from .domain import Domain
    from .domain_services import DomainServices
    from .domain_services_webhotel import DomainServicesWebhotel
    from .domain_status import DomainStatus
    from .domains_domain_id_dns_post201response import DomainsDomainIdDnsPost201Response
    from .http_forward import HttpForward
    from .invoice import Invoice
    from .invoice_currency import InvoiceCurrency
    from .invoice_status import InvoiceStatus
    from .invoice_type import InvoiceType
    from .mx import Mx
    from .mx_type import MxType
    from .srv import Srv
    from .srv_type import SrvType
    from .tlsa import Tlsa
    from .tlsa_type import TlsaType
    from .txt import Txt
    from .txt_type import TxtType
_dynamic_imports: typing.Dict[str, str] = {
    "A": ".a",
    "AType": ".a_type",
    "Aaaa": ".aaaa",
    "AaaaType": ".aaaa_type",
    "BaseRecord": ".base_record",
    "Cname": ".cname",
    "CnameType": ".cname_type",
    "DnsRecord": ".dns_record",
    "Domain": ".domain",
    "DomainServices": ".domain_services",
    "DomainServicesWebhotel": ".domain_services_webhotel",
    "DomainStatus": ".domain_status",
    "DomainsDomainIdDnsPost201Response": ".domains_domain_id_dns_post201response",
    "HttpForward": ".http_forward",
    "Invoice": ".invoice",
    "InvoiceCurrency": ".invoice_currency",
    "InvoiceStatus": ".invoice_status",
    "InvoiceType": ".invoice_type",
    "Mx": ".mx",
    "MxType": ".mx_type",
    "Srv": ".srv",
    "SrvType": ".srv_type",
    "Tlsa": ".tlsa",
    "TlsaType": ".tlsa_type",
    "Txt": ".txt",
    "TxtType": ".txt_type",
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
    "BaseRecord",
    "Cname",
    "CnameType",
    "DnsRecord",
    "Domain",
    "DomainServices",
    "DomainServicesWebhotel",
    "DomainStatus",
    "DomainsDomainIdDnsPost201Response",
    "HttpForward",
    "Invoice",
    "InvoiceCurrency",
    "InvoiceStatus",
    "InvoiceType",
    "Mx",
    "MxType",
    "Srv",
    "SrvType",
    "Tlsa",
    "TlsaType",
    "Txt",
    "TxtType",
]
