"""Software Bill of Materials generator that creates CycloneDX and SPDX formats from Python dependency trees"""

from .core import SbomGen

__all__ = ["SbomGen"]
__version__ = "1.0.0"
