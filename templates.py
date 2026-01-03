from abc import ABC, abstractmethod
from typing import Dict, Any, List

class Template(ABC):
    @abstractmethod
    def render(self, **kwargs) -> Dict[str, Any]:
        """Return machine-readable dict ready for JSON serialization."""


class BenefitsBlockTemplate(Template):
    def render(self, benefits: str) -> Dict[str, Any]:
        return {"benefits": [b.strip() for b in benefits.split(",") if b]}


class UsageBlockTemplate(Template):
    def render(self, usage: str) -> Dict[str, Any]:
        return {"usage_instructions": usage}


class SafetyBlockTemplate(Template):
    def render(self, side_effects: str) -> Dict[str, Any]:
        return {"side_effects": side_effects}


class FAQPageTemplate(Template):
    def render(self, product_name: str, qas: List[Dict[str, str]]) -> Dict[str, Any]:
        from collections import OrderedDict
        od = OrderedDict()
        od["page_type"] = "faq"
        od["product_name"] = product_name
        od["faqs"] = qas
        return od


class ProductPageTemplate(Template):
    def render(self, product_page: Dict[str, Any]) -> Dict[str, Any]:
        # passthrough – caller prepares full structure
        return product_page


class ComparisonPageTemplate(Template):
    def render(self, comparison_page: Dict[str, Any]) -> Dict[str, Any]:
        # passthrough – caller already prepared full structure
        return comparison_page
