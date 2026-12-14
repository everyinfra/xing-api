# Xing API

[English](#english) · [中文](#中文)

## English

This repo reads public Xing data with Python or curl. You can search jobs by keyword and read a job's details, a company page, and a member's public profile. You need one EveryInfra API key. You do not need a Xing account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Xing API has 4 capabilities, all listed on the platform page: <https://everyinfra.com/en/xing-api?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/xing-api.git
cd xing-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py jobs "software engineer" --out jobs.csv
python main.py job "<job url>" --out job.json
python main.py company sap --out company.json
python main.py profile https://www.xing.com/profile/Lars_Hinrichs --out profile.json
```

- Without `--location`, `jobs` searches Berlin.
- `job` takes a /jobs/ link (the `url` from a `jobs` row) and `profile` takes a /profile/ member link; they are not interchangeable.
- For `company`, pass a short name such as sap or an xing.com/pages/ company link.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xing","action":"jobs","params":{"keyword":"software engineer"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `job_detail`, `company`, and `profile` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `jobs` | $1.39 |
| `job_detail` | $1.39 |
| `company` | $1.39 |
| `profile` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `jobs` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `jobs` (jobs)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `company` | Company name. |
| `location` | Location description passed through as is; the format varies by platform. |
| `salary_min` | Lower end of the salary range. |
| `salary_max` | Upper end of the salary range. |
| `salary_median` | Median salary. |
| `salary_currency` | Salary currency. |
| `employment_type` | Employment type (full-time, part-time, contract). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/xing-api/jobs?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_fields_jobs>

#### `job_detail` (job details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `company` | Company name. |
| `company_url` | Link to the company page. |
| `location` | Location description passed through as is; the format varies by platform. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `salary_min` | Lower end of the salary range. |
| `salary_max` | Upper end of the salary range. |
| `salary_median` | Median salary. |
| `salary_currency` | Salary currency. |
| `employment_type` | Employment type (full-time, part-time, contract). |
| `career_level` | Career level (intern, professional, management, and so on). |
| `discipline` | Professional field category, from Xing's job function system for German-speaking markets. |
| `industry` | Industry. |
| `remote_option` | Remote work option. |
| `company_size` | Company size range. |
| `apply_url` | Application link. |
| `valid_through` | Date until which the job posting is valid. |
| `keywords` | Keyword tags. |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `description` | Summary or description, usually shorter than text. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/xing-api/job_detail?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_fields_job_detail>

#### `company` (company)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `summary` | Personal summary. |
| `description` | Summary or description, usually shorter than text. |
| `industry` | Industry. |
| `website` | External website entered by the account or business. |
| `founded_year` | Year the company was founded. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `employee_count` | Number of employees. |
| `company_size` | Company size range. |
| `locations` | List of work locations. |
| `logo_url` | Company logo. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/xing-api/company?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_fields_company>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `headline` | One-line title. |
| `location` | Location description passed through as is; the format varies by platform. |
| `city` | City name in the platform's language, not normalized. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `current_company` | Company the person currently works at. |
| `current_title` | Current job title. |
| `is_premium` | Whether the user is a paid Xing member. |
| `avatar_url` | Avatar image link. |
| `skills` | Skill tags. |
| `languages` | Languages the person speaks. |
| `interests` | Interest tags. |
| `timeline` | Career history timeline. |
| `url` | Link to the record on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/xing-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_fields_profile>

### FAQ

**Do I need a Xing account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_faq>

**Can I connect the Xing API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_faq>.

**What legal points apply when I use Xing data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Xing data can I get?**

The EveryInfra Xing API has 4 capabilities:

- jobs
- job details
- company
- profile or object details

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/xing-api?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py jobs "software engineer" --out jobs.csv` | 2026-12-06 01:29 | 20 | $0.001389 |
| `python main.py job "<job url>" --out job.json` | 2026-12-06 01:29 | 1 | $0.001389 |
| `python main.py company sap --out company.json` | 2026-12-06 01:29 | 1 | $0.001389 |
| `python main.py profile https://www.xing.com/profile/Lars_Hinrichs --out profile.json` | 2026-12-06 01:30 | 1 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Xing 公开数据：按关键词搜职位，读职位详情、公司资料和会员公开档案。只需一把 EveryInfra API Key，不用 Xing 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Xing 共 4 个能力：<https://everyinfra.com/xing-api?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/xing-api.git
cd xing-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py jobs "software engineer" --out jobs.csv
python main.py job "<职位链接>" --out job.json
python main.py company sap --out company.json
python main.py profile https://www.xing.com/profile/Lars_Hinrichs --out profile.json
```

- `jobs` 不加 `--location` 时在 Berlin 搜。
- `job` 传 /jobs/ 职位链接（用 `jobs` 结果里的 `url`），`profile` 传 /profile/ 会员档案链接，两种不能混用。
- `company` 传公司短名（如 sap）或 xing.com/pages/ 公司链接。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xing","action":"jobs","params":{"keyword":"software engineer"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`job_detail`、`company`、`profile` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 职位搜索 | `jobs` | $1.39 |
| 职位详情 | `job_detail` | $1.39 |
| 公司资料 | `company` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- `jobs` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `jobs`（职位搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `company` | 公司名称。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `salary_min` | 薪酬区间下限。 |
| `salary_max` | 薪酬区间上限。 |
| `salary_median` | 薪酬中位数。 |
| `salary_currency` | 薪酬币种。 |
| `employment_type` | 雇佣类型（全职/兼职/合同工）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/xing-api/jobs?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_fields_jobs>

#### `job_detail`（职位详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `company` | 公司名称。 |
| `company_url` | 公司主页链接。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `country` | 国家或地区。 |
| `salary_min` | 薪酬区间下限。 |
| `salary_max` | 薪酬区间上限。 |
| `salary_median` | 薪酬中位数。 |
| `salary_currency` | 薪酬币种。 |
| `employment_type` | 雇佣类型（全职/兼职/合同工）。 |
| `career_level` | 职业层级（实习/专业人员/管理层等）。 |
| `discipline` | 专业领域分类，Xing 的德语区职能体系。 |
| `industry` | 所属行业。 |
| `remote_option` | 远程办公选项。 |
| `company_size` | 公司规模区间。 |
| `apply_url` | 投递链接。 |
| `valid_through` | 岗位有效期截止日。 |
| `keywords` | 关键词标签。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `description` | 简介或描述，通常比 text 短。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/xing-api/job_detail?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_fields_job_detail>

#### `company`（公司资料）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `summary` | 个人简介。 |
| `description` | 简介或描述，通常比 text 短。 |
| `industry` | 所属行业。 |
| `website` | 账号或商家填写的外链网址。 |
| `founded_year` | 公司成立年份。 |
| `follower_count` | 粉丝数。 |
| `employee_count` | 员工数。 |
| `company_size` | 公司规模区间。 |
| `locations` | 工作地点列表。 |
| `logo_url` | 公司 logo。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/xing-api/company?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_fields_company>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `name` | 名称。 |
| `headline` | 一句话头衔：profile 是个人当前职位或职业头衔，company 是公司主页上的标语。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `country` | 国家或地区。 |
| `current_company` | 当前所在公司。 |
| `current_title` | 当前职位名称。 |
| `is_premium` | 是否为 Xing 付费会员。 |
| `avatar_url` | 头像图片链接。 |
| `skills` | 技能标签。 |
| `languages` | 掌握的语言。 |
| `interests` | 兴趣标签。 |
| `timeline` | 职业经历时间线。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/xing-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_fields_profile>

### 常见问题

**调用时要不要提供 Xing 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_faq>

**能把 Xing 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_faq>。

**用 Xing 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Xing 的哪些数据？**

Xing 有 4 个能力：职位搜索、职位详情、公司资料、主页或对象详情。每个能力的参数和返回字段见平台页 <https://everyinfra.com/xing-api?utm_source=github&utm_medium=example_repo&utm_campaign=xing-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py jobs "software engineer" --out jobs.csv` | 2026-12-06 01:29 | 20 | $0.001389 |
| `python main.py job "<职位链接>" --out job.json` | 2026-12-06 01:29 | 1 | $0.001389 |
| `python main.py company sap --out company.json` | 2026-12-06 01:29 | 1 | $0.001389 |
| `python main.py profile https://www.xing.com/profile/Lars_Hinrichs --out profile.json` | 2026-12-06 01:30 | 1 | $0.001389 |

`job_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "159150774.cf1102",
  "title": "Senior Solution Engineer (m/w/d)",
  "language": "de",
  "posted_at": "2026-11-12T17:03:22+00:00"
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
