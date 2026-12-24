import csv
ADVICE={"allow":"Confirm the change was authorized and record who approved it",
        "review":"Hold the change until a reviewer approves or rejects it",
        "deny":"Check the change was blocked and find out why it was attempted"}

def finding(r):
    if any(not v.strip() for v in r.values()): return "rejected: missing value"
    if r["severity"] not in ("low","medium","high"): return "rejected: invalid severity"
    if r["decision"] not in ADVICE: return "rejected: invalid decision"
    if r["severity"]=="high" and r["decision"]!="deny": return "P1"
    if r["severity"] in ("high","medium"): return "P2"
    return "P3"

def save(name,rows):
    with open(name,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

data=list(csv.DictReader(open("practice-data.csv")))
obs=[r for r in data if r["event_type"]=="configuration_change"]
out=sorted([{"priority":finding(r),"event_id":r["event_id"],"asset":r["asset"],"service":r["service"],
  "severity":r["severity"],"decision":r["decision"],"recommendation":ADVICE[r["decision"]]} for r in obs],
  key=lambda x:(x["priority"],x["event_id"]))
save("defensive-findings.csv",out)
p="/".join(str(sum(x["priority"]==k for x in out)) for k in ("P1","P2","P3"))
print("Configuration observations:",len(out),"| P1/P2/P3:",p)

def test(i,name,exp,seen):
    return {"test_id":i,"test_case":name,"expected":exp,"observed":seen,"pass_fail":"PASS" if exp==seen else "FAIL","evidence":"test-log.txt"}
tests=[
 test("T01","Normal input: configuration observations","11",str(len(out))),
 test("T02","Missing input (synthetic: blank asset)","rejected: missing value",finding(dict(obs[0],asset=""))),
 test("T03","Constraint violation (synthetic: severity=critical)","rejected: invalid severity",finding(dict(obs[0],severity="critical")))]
save("validation-results.csv",tests)
for t in tests: print(t["test_id"],t["pass_fail"],"| expected:",t["expected"],"| observed:",t["observed"])
