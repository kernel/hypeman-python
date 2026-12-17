# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["CapabilitiesHost"]


class CapabilitiesHost(BaseModel):
    arch: str
    """Host CPU architecture"""

    os: str
    """Host operating system"""

    cpu_model: Optional[str] = None
    """Whitespace-normalized CPU model when reported by the host"""
