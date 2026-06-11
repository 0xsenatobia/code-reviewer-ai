# code-reviewer-ai — Static code review with AI heuristics
import re, collections

class CodeReviewerAI:
    RULES = [
        {"name":"hardcoded_secrets","pattern":r"(password|secret|api_key|token)\s*=\s*[\'][^\']+[\']","msg":"Hardcoded secret — use env vars","severity":"HIGH"},
        {"name":"bare_except","pattern":r"except\s*:","msg":"Bare except — specify exception type","severity":"MEDIUM"},
        {"name":"print_debug","pattern":r"print\([^)]*\)","msg":"Debug print — use logging","severity":"LOW"},
        {"name":"deep_nesting","pattern":r"\s{16,}(if|for|while) ","msg":"Deep nesting — refactor","severity":"MEDIUM"},
        {"name":"no_type_hint","pattern":r"def \w+\([^:)]*\):","msg":"Missing type hints","severity":"INFO"},
    ]

    def review(self, code):
        findings = []
        for rule in self.RULES:
            for m in re.finditer(rule["pattern"], code):
                findings.append({"rule":rule["name"],"line":code[:m.start()].count("\n")+1,"msg":rule["msg"],"severity":rule["severity"]})
        return sorted(findings, key=lambda x: {"HIGH":0,"MEDIUM":1,"LOW":2,"INFO":3}[x["severity"]])

    def summary(self, findings):
        c = collections.Counter(f["severity"] for f in findings)
        return {"total":len(findings),"high":c["HIGH"],"medium":c["MEDIUM"],"low":c["LOW"]}

if __name__ == "__main__":
    reviewer = CodeReviewerAI()
    code = """password = "admin123"
def process(data):
    try:
        print(data)
    except:
        pass"""
    for r in reviewer.review(code):
        print(f"[{r['severity']}] Line {r['line']}: {r['msg']}")
