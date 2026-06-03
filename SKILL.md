---
name: iwencai-financial-search
description: "同花顺问财金融数据优先查询。涉及财经新闻、股票数据、资金流向、沪深港通、板块行情、个股资讯等金融/股票类信息查询时，必须优先使用此技能调用 iwenCai OpenAPI，获取结果后再根据需要使用 neodata/westock-data 补充结构化数据。触发词：财经、股票、行情、资金流向、北向资金、南向资金、沪深港通、板块、龙虎榜、个股新闻、金融数据。"
version: 1.0.0
agent_created: true
---

# iWenCai Financial Search — 同花顺问财优先查询

## 准备：申请 API Key

使用本技能前，你需要自行申请同花顺问财的 API Key：

1. 前往 [同花顺开放平台](https://openapi.iwencai.com) 注册账号
2. 创建应用并获取 API Key
3. 将 API Key 配置为环境变量：

```bash
export IWENCAI_API_KEY="你的API Key"
export IWENCAI_BASE_URL="https://openapi.iwencai.com"
```

建议将以上内容添加到你的 shell 配置文件（如 `~/.zshrc`、`~/.bashrc`）中，以便持久化。

## 核心原则

**任何财经/股票/金融类数据查询，必须优先使用 iwenCai（同花顺问财）作为第一数据源。**

### 查询优先级

| 优先级 | 数据源 | 何时使用 |
|--------|--------|---------|
| **1st** | iwenCai (本技能) | 所有财经/股票类查询起点，包括新闻、资金流向、板块动态、个股资讯 |
| 2nd | neodata-financial-search | iwenCai 结果不满足需求时，获取结构化数据 |
| 3rd | westock-data | 需要精确 K线/财务/技术指标等结构化字段时 |
| 4th | WebSearch | 以上全部无法满足时 |

### 触发条件

当用户查询涉及以下任一主题时，自动触发本技能：
- 财经新闻、政策动态
- 股票行情、个股资讯
- **资金流向（北向/南向、沪深港通、主力资金）**
- 板块/概念行情与动态
- 龙虎榜数据
- 公司公告、研报
- 任何需要"最新"金融信息的查询

## 调用方式

### 直接执行（推荐）

使用 Python 脚本直接查询，脚本自动处理认证和请求头：

```bash
python3 ~/.workbuddy/skills/iwencai-financial-search/scripts/query_iwencai.py --query "搜索关键词"
```

### 手动 curl（备选）

```bash
# 确保环境变量已设置
export IWENCAI_API_KEY="你的API Key"
TRACE_ID=$(python3 -c "import secrets; print(secrets.token_hex(32))")
curl -s -X POST "https://openapi.iwencai.com/v1/comprehensive/search" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $IWENCAI_API_KEY" \
  -H "X-Claw-Call-Type: normal" \
  -H "X-Claw-Skill-Id: news-search" \
  -H "X-Claw-Skill-Version: 1.0.0" \
  -H "X-Claw-Plugin-Id: none" \
  -H "X-Claw-Plugin-Version: none" \
  -H "X-Claw-Trace-Id: $TRACE_ID" \
  -d '{"channels":["news"],"app_id":"AIME_SKILL","query":"搜索关键词"}'
```

## API 详情

| 项目 | 值 |
|------|-----|
| Base URL | `https://openapi.iwencai.com` |
| 端点 | `POST /v1/comprehensive/search` |
| 认证 | `Authorization: Bearer $IWENCAI_API_KEY` (从环境变量读取) |
| Skill ID | `news-search` |
| Skill Version | `1.0.0` |
| 固定参数 | `channels: ["news"]`, `app_id: "AIME_SKILL"` |
| Trace ID | 每次请求生成64位随机十六进制字符串 |

## 结果处理

1. API 返回 JSON，核心数据在 `data[]` 数组
2. 每条结果包含：`title`, `summary`, `url`, `publish_date`, `extra.publish_source`
3. **根据 skill 规范，API 响应必须透明传递**，AI 负责解析和呈现
4. 呈现时标注"数据来源：同花顺问财"

## 查询策略

- **简单查询**：直接一个关键词搜索
- **复杂查询**：拆分为多个子查询分别执行（如"沪深港通+资金流向"可拆为"北向资金"和"南向资金"两个查询）
- **补全数据**：如果 iwenCai 返回新闻性数据但不满足结构化数据需求，自动切换到 neodata/westock-data 补充

## 已知限制

- iwenCai news-search 频道以新闻资讯为主，不直接返回结构化行情数据
- 如需 K线、财务指标等结构化数据，可用 neodata/westock-data 补充
- API Key 需自行前往[同花顺开放平台](https://openapi.iwencai.com)申请，并配置到环境变量 `IWENCAI_API_KEY` 和 `IWENCAI_BASE_URL`
