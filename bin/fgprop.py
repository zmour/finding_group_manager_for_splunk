STATUS = {"new": "1", "in progress": "2", "pending": "3", "resolved": "4", "closed": "5"}


def propagate(service, row):
    ids = row.get("included") or []
    ids = [x for x in (ids if isinstance(ids, list) else [ids]) if x]
    if not ids:
        return []
    body = {"ruleUIDs": ids}
    st = row.get("status_id") or STATUS.get(str(row.get("status", "")).lower())
    if st:
        body["status"] = st
    if row.get("owner") and row.get("owner") != "unassigned":
        body["newOwner"] = row["owner"]
    if row.get("urgency"):
        body["urgency"] = row["urgency"]
    if row.get("disposition") and row.get("disposition") not in ("undetermined", ""):
        body["disposition"] = row["disposition"]
    body["comment"] = "Propagated from finding group " + str(row.get("group_id", ""))
    return [("POST", "/services/notable_update", body, str(len(ids)) + " finding(s): " + ", ".join(k + "=" + str(v) for k, v in body.items() if k not in ("ruleUIDs", "comment")))]


OPS = {"propagate": propagate}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)
