# -*- coding: utf-8 -*-
"""全花园自动目录构建器。

抓取 owner 名下全部 garden 前缀仓库，输出 INDEX.md（按系列分组的目录表）与 index.json。
公开数据即可运行（无需凭据）；设 GITHUB_TOKEN 可提高速率限制。
用法：python tools/build_index.py [--owner yimeng2026] [--out .]
"""
import argparse
import json
import os
import sys
import time
import urllib.request

API = "https://api.github.com"
SERIES = {"G": "G 系 · 硬件研究线（已结项）", "H": "H 系 · 协议/软件/模型线",
          "I": "I 系 · 领域推广线", "J": "J 系 · 证据纪律横向铺开",
          "K": "K 系 · 对照/污染/差距/元审计"}


def _get(url, token=None):
    req = urllib.request.Request(url, headers={"User-Agent": "garden-index",
                                               **({"Authorization": "Bearer " + token}
                                                  if token else {})})
    for i in range(8):
        try:
            import urllib.error
            r = urllib.request.urlopen(req, timeout=90)
            return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) or e.code >= 500:
                import time as t
                t.sleep(5)
                continue
            raise
        except Exception:
            import time as t
            t.sleep(5)
    raise SystemExit("network failed: %s" % url)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", default="yimeng2026")
    ap.add_argument("--out", default=".")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    a = ap.parse_args()

    repos, page = [], 1
    while True:
        batch = _get("%s/users/%s/repos?per_page=100&page=%d" % (API, a.owner, page), a.token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    repos = [r for r in repos if r["name"].startswith("garden")]
    repos.sort(key=lambda r: r["name"])

    rows = []
    for r in repos:
        desc = r.get("description") or ""
        code = ""
        if " | " in desc:
            head = desc.split(" | ")[0].strip()
            if len(head) <= 3 and head[:1] in "GHIJK":
                code = head
        series = code[:1] if code else "生态"
        # CI 最近结论（公开仓库的 check-runs）
        sha_r = _get("%s/repos/%s/%s/git/ref/heads/%s" % (API, a.owner, r["name"],
                                                          r["default_branch"]), a.token)
        ci = "unknown"
        try:
            sha = sha_r["object"]["sha"]
            cr = _get("%s/repos/%s/%s/commits/%s/check-runs" % (API, a.owner, r["name"], sha),
                      a.token)
            runs = cr.get("check_runs", [])
            if runs and all(c["status"] == "completed" for c in runs):
                ci = "success" if all(c["conclusion"] == "success" for c in runs) else "failure"
        except Exception:
            pass
        # 专利判定
        patent = "-"
        for cand in ["patents/专利模板说明.md", "patents/不立专利说明.md"]:
            t = _get("%s/repos/%s/%s/contents/%s" % (API, a.owner, r["name"],
                                                     urllib.parse.quote(cand, safe="")), a.token)
            try:
                import base64
                txt = base64.b64decode(t.get("content", "") or "").decode("utf-8", "replace")
                for line in txt.split("\n"):
                    if line.startswith("**判定"):
                        patent = line.replace("**", "").replace("判定：", "")[:40]
                        break
            except Exception:
                pass
            if patent != "-":
                break
        rows.append({"repo": "%s/%s" % (a.owner, r["name"]), "code": code or "生态",
                     "series": series, "description": desc, "ci": ci,
                     "pushed_at": (r.get("pushed_at") or "")[:10], "patent": patent})

    order = ["G", "H", "I", "J", "K", "生态"]
    lines = ["# 千界花园 · 全花园目录（自动生成）", "",
             "由 `tools/build_index.py` 自动构建（周定时重建）。"
             "任何人可按此目录找到对应研究线/模板/工具。", ""]
    for s in order:
        grp = [r for r in rows if r["series"] == s]
        if not grp:
            continue
        lines.append("## %s（%d）" % (SERIES.get(s, s), len(grp)))
        lines.append("")
        lines.append("| 仓库 | 编号 | 定位 | CI | 最近推送 | 专利判定 |")
        lines.append("|---|---|---|---|---|---|")
        for r in grp:
            name = r["repo"].split("/")[1]
            title = r["description"].split(" | ", 1)[1] if " | " in r["description"] else ""
            link = "[%s](https://github.com/%s)" % (name, r["repo"])
            lines.append("| %s | %s | %s | %s | %s | %s |" % (
                link, r["code"], title[:44], r["ci"], r["pushed_at"], r["patent"]))
        lines.append("")
    lines += ["## 生态与工具仓（非研究线）", ""]
    eco = [r for r in rows if r["series"] == "生态"]
    for r in eco:
        lines.append("- [%s](https://github.com/%s) — %s（CI=%s）" % (
            r["repo"].split("/")[1], r["repo"], r["description"][:60], r["ci"]))
    lines += ["", "---", "",
              "English: this catalog is auto-generated weekly. All repositories are public; "
              "the patent drafts under `patents/` are **open templates** anyone may use for "
              "their own patent applications — this account files no patents and claims no rights.",
              "", "重建：`python tools/build_index.py --owner %s --out .`" % a.owner, ""]
    open(os.path.join(a.out, "INDEX.md"), "w", encoding="utf-8", newline="
").write(
        "\n".join(lines).replace("\\n", "\n"))
    jp = os.path.join(a.out, "index.json")
    json.dump(rows, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({"repos": len(rows), "by_series": {s: sum(1 for r in rows if r["series"] == s)
                                                        for s in order}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
