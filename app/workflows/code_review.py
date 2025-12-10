from app.engine import register_tool
import random

@register_tool("extract_functions")
def extract_functions(state):
    code = state.get("code", "")
    functions = [line.strip() for line in code.split('\n') if line.strip().startswith("def ")]
    return {"functions": functions, "logs": state.get("logs", []) + ["Extracted functions"]}

@register_tool("check_complexity")
def check_complexity(state):
    functions = state.get("functions", [])
    complexity_score = len(functions) * 2 + random.randint(1, 5)
    return {"complexity_score": complexity_score, "logs": state.get("logs", []) + [f"Complexity score: {complexity_score}"]}

@register_tool("detect_issues")
def detect_issues(state):
    code = state.get("code", "")
    issues = []
    if "print(" in code:
        issues.append("Avoid print statements ")
    if "except:" in code:
        issues.append("Avoid bare except clauses")
    
    return {"issues": issues, "issue_count": len(issues), "logs": state.get("logs", []) + [f"Found {len(issues)} issues"]}

@register_tool("suggest_improvements")
def suggest_improvements(state):
    issues = state.get("issues", [])
    improvements = []
    for issue in issues:
        improvements.append(f"Fix: {issue}")
    
    current_quality = state.get("quality_score", 0)
    new_quality = current_quality + 20
    
    return {"improvements": improvements, "quality_score": new_quality, "logs": state.get("logs", []) + ["Generated improvements"]}

@register_tool("quality_gate")
def quality_gate(state):
    score = state.get("quality_score", 0)
    threshold = state.get("threshold", 80)
    
    if score >= threshold:
        return {"status": "passed"}, "__END__"
    else:
        return {"status": "needs_improvement"}, "suggest_improvements"
