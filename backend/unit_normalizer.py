"""
Parametric AI - Unit Normalizer & Dimensional Harmonization Engine
Parses fractions, mixed imperial expressions, and converts to standardized metric/SI metrics.
"""

import re
from typing import Dict, Any, Optional


class UnitNormalizer:
    @staticmethod
    def parse_fraction(fraction_str: str) -> float:
        """Converts strings like '50-1/4 in', '7/8\"', '24 1/2' to floats safely."""
        try:
            s = str(fraction_str or "").strip()
            
            # Format: '50-1/4 in' or '50 1/4'
            match = re.match(r'^(\d+)[-\s]+(\d+)/(\d+)', s)
            if match:
                whole = float(match.group(1))
                num = float(match.group(2))
                den = float(match.group(3))
                return whole + (num / den)
            
            # Format: '7/8 in' or '1/2"'
            match = re.match(r'^(\d+)/(\d+)', s)
            if match:
                return float(match.group(1)) / float(match.group(2))
            
            # General float/int extraction
            num_match = re.search(r'[-+]?\d*\.\d+|\d+', s)
            if num_match:
                return float(num_match.group(0))
                
            return 0.0
        except Exception:
            return 0.0

    @classmethod
    def normalize_attribute(cls, label: str, raw_value: Any, raw_uom: str) -> Dict[str, Any]:
        """Normalizes a raw value and unit of measure into standard metric & decimal expressions."""
        if raw_value is None:
            return {
                "label": label,
                "raw_value": "",
                "raw_uom": raw_uom or "",
                "decimal_value": "",
                "normalized_value": None,
                "normalized_uom": "N/A",
                "is_converted": False
            }

        val_str = str(raw_value).strip()
        uom_str = str(raw_uom or "").strip().lower()

        # Inferred UOM if raw_uom is blank but present in value string
        if not uom_str:
            if 'in' in val_str.lower() or '"' in val_str:
                uom_str = 'in'
            elif 'ft' in val_str.lower() or "'" in val_str:
                uom_str = 'ft'
            elif 'mm' in val_str.lower():
                uom_str = 'mm'
            elif 'lbs' in val_str.lower() or 'lb' in val_str.lower():
                uom_str = 'lb'
            elif 'rpm' in val_str.lower():
                uom_str = 'rpm'
            elif 'v' in val_str.lower() and re.search(r'\d+\s*v\b', val_str.lower()):
                uom_str = 'v'
            elif 'a' in val_str.lower() and re.search(r'\d+\s*a\b', val_str.lower()):
                uom_str = 'a'

        parsed_decimal = cls.parse_fraction(val_str)
        norm_val: Optional[float] = None
        norm_uom: str = uom_str.upper() if uom_str else "N/A"

        # Standard Metric / SI Unit Harmonization
        if uom_str in ["in", "inch", "inches", '"']:
            norm_val = round(parsed_decimal * 25.4, 2)  # mm
            norm_uom = "mm"
        elif uom_str in ["ft", "feet", "foot", "'"]:
            norm_val = round(parsed_decimal * 0.3048, 2)  # meters
            norm_uom = "m"
        elif uom_str in ["lb", "lbs", "pound", "pounds"]:
            norm_val = round(parsed_decimal * 0.453592, 2)  # kg
            norm_uom = "kg"
        elif uom_str in ["oz", "ounce", "ounces"]:
            norm_val = round(parsed_decimal * 0.0283495, 3)  # kg
            norm_uom = "kg"
        elif uom_str in ["v", "volts", "voltage"]:
            norm_val = parsed_decimal
            norm_uom = "V"
        elif uom_str in ["a", "amps", "amperage"]:
            norm_val = parsed_decimal
            norm_uom = "A"
        elif uom_str in ["dba", "db"]:
            norm_val = parsed_decimal
            norm_uom = "dBA"
        elif uom_str in ["kw-hr", "kwh"]:
            norm_val = parsed_decimal
            norm_uom = "kWh"
        elif uom_str in ["rpm"]:
            norm_val = parsed_decimal
            norm_uom = "RPM"
        elif uom_str in ["mm", "m", "kg"]:
            norm_val = parsed_decimal
            norm_uom = uom_str
        else:
            norm_val = parsed_decimal if parsed_decimal > 0 else None
            norm_uom = uom_str.upper() if uom_str else "N/A"

        return {
            "label": label,
            "raw_value": raw_value,
            "raw_uom": raw_uom,
            "decimal_value": round(parsed_decimal, 3) if parsed_decimal > 0 else raw_value,
            "normalized_value": norm_val,
            "normalized_uom": norm_uom,
            "is_converted": norm_val is not None and str(norm_uom).upper() != str(raw_uom or "").upper()
        }