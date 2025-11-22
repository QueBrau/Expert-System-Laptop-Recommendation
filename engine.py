from dataclasses import dataclass
from typing import List, Set, Dict, Any

@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""

class ForwardChainingEngine:
    def __init__(self, rules: List[Rule]):
        self.rules = rules
        self.facts: Set[str] = set()
        self.trace: List[Dict[str, Any]] = []

    def assert_facts(self, initial: List[str]) -> None:
        self.facts.update(initial)

    def can_fire(self, rule: Rule) -> bool:
        all_antecedents_satisfied = all(ant in self.facts for ant in rule.antecedents)
        consequent_not_known = rule.consequent not in self.facts
        return all_antecedents_satisfied and consequent_not_known

    def run(self) -> None:
        fired = True
        while fired:
            fired = False
            fireable_rules = [rule for rule in self.rules if self.can_fire(rule)]
            
            if fireable_rules:
                selected_rule = max(fireable_rules, key=lambda r: r.priority)
                self.facts.add(selected_rule.consequent)
                
                self.trace.append({
                    "rule": selected_rule.name,
                    "fired": selected_rule.consequent,
                    "antecedents": selected_rule.antecedents
                })
                
                fired = True

    def conclusions(self) -> Dict[str, List[str]]:
        recommendations = []
        specs = []
        other_facts = []
        
        for fact in self.facts:
            if fact.startswith("recommend:"):
                recommendations.append(fact.replace("recommend:", ""))
            elif fact.startswith("spec:"):
                specs.append(fact.replace("spec:", ""))
            else:
                other_facts.append(fact)
        
        return {
            "recommendations": recommendations,
            "specs": specs,
            "other_facts": other_facts
        }
