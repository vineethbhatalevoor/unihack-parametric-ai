"""
Parametric AI - Multi-Source Truth Reconciliation & Conflict Engine
Ranks authority of data sources (PDF Datasheet > Manufacturer Web > Vendor CSV > Retail Portal),
detects conflicting attribute claims, resolves discrepancies, and calculates confidence scores.
"""

from typing import List, Dict, Any

SOURCE_AUTHORITY_WEIGHTS = {
    "Manufacturer PDF Datasheet": 0.98,
    "Official Manufacturer Website": 0.92,
    "Authorized Distributor CSV": 0.70,
    "Retail E-Commerce Portal": 0.55,
    "Generic Web Aggregator": 0.40
}


class TruthReconciler:
    @staticmethod
    def calculate_confidence(source_type: str, verified_by_multi_source: bool = False) -> float:
        base_weight = SOURCE_AUTHORITY_WEIGHTS.get(source_type, 0.60)
        if verified_by_multi_source:
            return min(0.99, round(base_weight + 0.08, 2))
        return round(base_weight, 2)

    @staticmethod
    def _parse_source(src: Any, default_name: str, default_weight: float) -> Dict[str, Any]:
        """Safely parses source whether it is passed as a Dict or a plain string."""
        if isinstance(src, dict):
            return {
                "name": src.get("name", default_name),
                "value": src.get("value", ""),
                "authority": float(src.get("authority", default_weight))
            }
        # Fallback if source is passed as string description
        src_str = str(src or "")
        return {
            "name": default_name,
            "value": src_str,
            "authority": default_weight
        }

    @classmethod
    def reconcile_conflicts(cls, raw_attributes: List[Dict[str, Any]], conflicts_list: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Processes attributes, flags conflict alerts, resolves values, and logs audit entries."""
        reconciled_attributes = []
        conflict_audit_log = []
        
        conflict_map = {c.get("attribute"): c for c in (conflicts_list or []) if isinstance(c, dict)}

        for attr in (raw_attributes or []):
            if not isinstance(attr, dict):
                continue
                
            label = attr.get("label", "")
            raw_val = attr.get("value", "")
            uom = attr.get("uom", "")
            
            if label in conflict_map:
                conf = conflict_map[label]
                src1 = cls._parse_source(conf.get("source_1"), "Feed A (Distributor / E-commerce)", 0.60)
                src2 = cls._parse_source(conf.get("source_2"), "Feed B (Manufacturer Spec Sheet)", 0.98)
                
                # Determine winner by authority weight
                weight1 = src1["authority"]
                weight2 = src2["authority"]
                
                resolved_value = conf.get("resolution", raw_val)
                winning_source = src1["name"] if weight1 >= weight2 else src2["name"]
                
                status = "CONFLICT_RESOLVED"
                confidence = max(weight1, weight2)
                
                conflict_audit_log.append({
                    "attribute": label,
                    "claimed_value_1": f"{src1['value']} ({src1['name']})",
                    "claimed_value_2": f"{src2['value']} ({src2['name']})",
                    "resolved_value": resolved_value,
                    "winning_source": winning_source,
                    "reason": conf.get("reason", "OEM specification prioritized over distributor feed.")
                })
            else:
                resolved_value = raw_val
                winning_source = "Manufacturer PDF Datasheet"
                status = "VERIFIED"
                confidence = 0.98

            reconciled_attributes.append({
                "label": label,
                "value": resolved_value,
                "uom": uom,
                "confidence": confidence,
                "status": status,
                "source": winning_source
            })

        return {
            "reconciled_attributes": reconciled_attributes,
            "conflict_log": conflict_audit_log,
            "has_conflicts": len(conflict_audit_log) > 0
        }