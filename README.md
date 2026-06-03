# iWenCai Financial Search — WorkBuddy 技能

> 同花顺问财金融数据查询 WorkBuddy 技能。通过同花顺开放平台 API 获取最新财经新闻、个股资讯、资金流向、板块动态等数据。

## 简介

本技能是同花顺问财（iWenCai）OpenAPI 的 WorkBuddy 封装，提供：
- 财经新闻、政策动态查询
- 股票行情、个股资讯
- 资金流向（北向/南向、沪深港通、主力资金）
- 板块/概念行情与动态
- 龙虎榜数据
- 公司公告、研报

## 安装

将本仓库内容放入 WorkBuddy 的 skills 目录：

```bash
git clone https://github.com/AARONROKIE/iwencai-financial-search.git \
  ~/.workbuddy/skills/iwencai-financial-search
```

## 配置 API Key

本技能需要你自己申请 API Key：

1. 前往 [同花顺开放平台](https://openapi.iwencai.com) 注册账号
2. 创建应用并获取 API Key
3. 配置到环境变量：

```bash
export IWENCAI_API_KEY="你的API Key"
export IWENCAI_BASE_URL="https://openapi.iwencai.com"
```

建议将以上内容添加到 `~/.zshrc` 或 `~/.bashrc` 中。

## 使用方法

### 直接执行（推荐）

```bash
python3 scripts/query_iwencai.py --query "北向资金今日流入"
```

### 手动 curl

```bash
export IWENCAI_API_KEY="你的API Key"
TRACE_ID=$(python3 -c "import secrets; print(secrets.token_hex(32))")
curl -s -X POST "https://openapi.iwencai.com/v1/comprehensive/search" \
  -H "Authorization: Bearer $IWENCAI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Claw-Trace-Id: $TRACE_ID" \
  -d '{"channels":["news"],"app_id":"AIME_SKILL","query":"北向资金"}'
```

## 文件结构

```
iwencai-financial-search/
├── SKILL.md                  # 技能主文件
├── scripts/
│   └── query_iwencai.py     # 同花顺问财查询脚本
└── .gitignore
```

## 数据来源

数据来源：同花顺问财（iWenCai）。本仓库仅为 API 客户端封装，不提供数据服务。
