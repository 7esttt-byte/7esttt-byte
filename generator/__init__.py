"""
GitHub Profile Generator
Generate stunning GitHub profile READMEs
"""

__version__ = "1.0.0"
__author__ = "Dr. Wissam Abdul Rasool Saber"

from .badges import BadgeGenerator
from .stats import StatsGenerator
from .templates import TemplateManager
from .animations import AnimationGenerator

__all__ = [
    'BadgeGenerator',
    'StatsGenerator',
    'TemplateManager',
    'AnimationGenerator'
]
