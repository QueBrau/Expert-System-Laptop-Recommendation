from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"

def collect_initial_facts():
    facts = []
    
    budget = input("What is your budget level? (low/medium/high): ").lower()
    if budget.startswith("h"):
        facts.append("budget_high")
    elif budget.startswith("m"):
        facts.append("budget_medium")
    elif budget.startswith("l"):
        facts.append("budget_low")
    
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
    
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
    
    if input("Do you need it for gaming? (y/n): ").lower().startswith("y"):
        facts.append("gaming")
    
    if input("Is it for office work only? (y/n): ").lower().startswith("y"):
        facts.append("office_only")
    
    if input("Do you need it for creative work (video/photo editing)? (y/n): ").lower().startswith("y"):
        facts.append("creative_work")
    
    if input("Do you need a large screen? (y/n): ").lower().startswith("y"):
        facts.append("large_screen")
    
    if input("Do you travel often? (y/n): ").lower().startswith("y"):
        facts.append("travel_often")
    
    os_pref = input("OS preference? (macos/linux/windows/none): ").lower()
    if os_pref.startswith("m"):
        facts.append("pref_os_macos")
    elif os_pref.startswith("l"):
        facts.append("pref_os_linux")
    
    if input("Do you need AI acceleration? (y/n): ").lower().startswith("y"):
        facts.append("needs_ai_accel")
    
    return facts

def main():
    rules = load_rules(KB_PATH)
    
    engine = ForwardChainingEngine(rules)
    initial_facts = collect_initial_facts()
    
    print(f"Initial facts: {initial_facts}\n")
    engine.assert_facts(initial_facts)
    engine.run()
    
    print(f"\n Results: ")
    conclusions = engine.conclusions()
    
    if conclusions["recommendations"]:
        print("\nRecommendation(s):")
        for rec in conclusions["recommendations"]:
            print(f"   {rec}")
            for trace_entry in engine.trace:
                if trace_entry["fired"] == f"recommend:{rec}":
                    print(f"    Explanation: derived from rule '{trace_entry['rule']}'")
                    print(f"    Based on: {trace_entry['antecedents']}")
    else:
        print("\nNo specific recommendations found based on your criteria.")
    
    if conclusions["specs"]:
        print("\nSpecifications:")
        for spec in conclusions["specs"]:
            print(f"   {spec}")
    
    print(f"\nAll derived facts: {sorted(engine.facts)}")
    
    print(f"\nRules fired ({len(engine.trace)}):")
    for i, trace_entry in enumerate(engine.trace, 1):
        print(f"  {i}. {trace_entry['rule']} → {trace_entry['fired']}")

if __name__ == "__main__":
    main()
