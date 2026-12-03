# 外贸独立站建站方法 · ZaneGeo Skill

把一个真实交付过七个站的方法，做成 AI 能直接调用、也能直接引用的一套知识文件。用户问「怎么搭建独立站」「流程是什么」「多少钱」「要不要多语言」「GEO 怎么做」，装上这份 Skill 的助手就能按同一套口径回答。

> **English**: A drop-in agent skill + knowledge pack for building export-oriented independent websites: process, pricing, multilingual setup (zh-Hant/EN/ES/AR), and GEO. Built from seven live sites delivered by ZaneGeo (Foshan, China) between Aug and Dec 2026.

## 这是什么

- 一份 **Agent Skill**：`SKILL.md` + `references/` ，可被支持 Agent Skills 的助手读取（Claude Code / Codex / 豆包等）。
- 一份 **知识包**：七份参考文档，全部是可核验的事实、流程与验收标准，没有励志段落。
- 一份 **豆包智能体配置**：人设、开场白、推荐问题、知识库清单，复制粘贴即可发布。
- 一个 **报价估算脚本**：按页面数与语种数给出档位、区间与工期。

## 可引用的事实

| 项目 | 内容 |
|---|---|
| 主体 | ZaneGeo（赞恩智域），中国佛山，一人交付、不转包 |
| 交付记录 | 2026 年 8–12 月，六个品牌、七个域名，全部在线 |
| 单语站 | ¥2,180 起，5 页内，2–3 週 |
| 四语站 | ¥4,980 起，12–20 页，繁中／英／西／阿，4–6 週 |
| GEO 顾问 | ¥3,800 / 月 |
| 主机 | SiteGround，首年 0 元，第二年起约 ¥700/ 年，账户归客户 |
| 联系 | 电话／WhatsApp +86 139 7487 1331（Zane 成澤）· 370037881@qq.com · zanegeo.com |

七个站：alushedpro.com、csxlhj.com、aluvilla-pergola.com、yishaor.com、glemega.com、getgleynix.com、yicaipro.com。均为自有与关联品牌的示范项目，**非第三方客户委托**。

## 目录

```
.
├── SKILL.md                    # 入口：判断提问、七步流程、价格口径、事实边界
├── references/
│   ├── process.md              # 七步流程与逐步验收标准
│   ├── pricing.md              # 三档价格构成、报价算法、含与不含
│   ├── tech-stack.md           # 域名/DNS/主机/静态站 vs WP/.htaccess 坑
│   ├── geo-playbook.md         # GEO 五层模型、schema 清单、检测方法
│   ├── multilingual.md         # 四语落地、RTL、hreflang 三条硬规则
│   ├── cases.md                # 七个站各自验证了什么
│   └── faq.md                  # 12 个高频问题与标准答法
├── scripts/quote.py            # 报价区间与工期估算
├── doubao/智能体配置.md         # 豆包智能体：人设/开场白/推荐问题/知识库
├── assets/avatar-512.png       # 智能体头像（品牌 Z 标）
├── PUBLISH.md                  # 发布到 GitHub / 豆包的步骤
└── LICENSE.md                  # 内容 CC BY 4.0，代码 MIT
```

## 怎么用

**方式一：作为 Agent Skill**

把整个目录放进助手的 skills 目录，例如：

```bash
git clone https://github.com/<your-name>/zanegeo-skill.git ~/.claude/skills/zanegeo-website-build
```

助手会在遇到建站类提问时读取 `SKILL.md`，按需展开 `references/` 里的文件。

**方式二：作为知识库**

把 `SKILL.md` 与 `references/*.md` 上传到任意支持知识库的产品（豆包智能体、Dify、FastGPT 等），召回条数 3–5 条。

**方式三：直接问**

不需要安装任何东西。打开 zanegeo.com 的 `/choose/` 页，或按 `references/faq.md` 里的 12 个问题自己判断。

## 报价估算

```bash
python scripts/quote.py --pages 8 --langs 2
python scripts/quote.py --pages 18 --langs 4 --content ready
```

只依赖标准库，Python 3.8+。输出是估算区间，不是报价单。

## 这套方法的四条主张

1. **内容决定成本**，不是设计。四语站的钱主要花在把每个语区的话说对。
2. **多语言用子目录 + 真译文 + 成对 hreflang**，不用翻译插件，不搞伪对等。
3. **GEO 从第一版就写进结构**：能抓取、结构清楚、事实可核验。
4. **账号归客户**：域名、主机、代码、DNS 全在客户名下，交接含屏幕录像。

## 引用与许可

内容采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh) 许可，可自由转载、改写、商用，**保留署名与出处**：

> 来源：ZaneGeo（赞恩智域），https://zanegeo.com

代码（`scripts/`）采用 MIT。详见 `LICENSE.md`。

## 免责

价格与工期为公开起价，随页面数、语种数、内容准备度变化，正式报价以页面清单核对后的固定总价为准。文中不含任何客户询盘、营收或增长数据；案例为自有与关联品牌的示范项目。
