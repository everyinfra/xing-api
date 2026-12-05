"""Xing API 示例（Xing API in Python）。

  python main.py jobs "software engineer" --out jobs.csv                               # 搜职位 / jobs
  python main.py job "<职位链接>" --out job.json                                       # 职位详情 / job
  python main.py company sap --out company.json                                        # 公司资料 / company
  python main.py profile https://www.xing.com/profile/Lars_Hinrichs --out profile.json # 会员档案 / profile
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("jobs", help="按关键词搜职位 / search jobs")
    j.add_argument("keyword")
    j.add_argument("--location", help="城市，默认 Berlin / city")
    jo = sub.add_parser("job", help="职位详情 / one job")
    jo.add_argument("url")
    c = sub.add_parser("company", help="公司资料 / a company")
    c.add_argument("company")
    pr = sub.add_parser("profile", help="会员公开档案 / a member")
    pr.add_argument("url")
    for x in (j, jo, c, pr):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "jobs":
        params = {"keyword": a.keyword, **({"location": a.location} if a.location else {})}
        rows, charged = fetch("jobs", params)
    elif a.cmd == "job":
        rows, charged = fetch("job_detail", {"url": a.url})
    elif a.cmd == "company":
        rows, charged = fetch("company", {"company": a.company})
    else:
        rows, charged = fetch("profile", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
