from dataclasses import dataclass
from shared.configuration import BaseConfiguration


@dataclass
class IndexConfiguration(BaseConfiguration):
    """Configuration for the ingestion graph. Inherits all base settings."""
    pass
