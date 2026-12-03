# 发布步骤：GitHub + 豆包

两件事分开做：GitHub 是「让 AI 和搜索引擎能抓到这套方法」，豆包智能体是「让人能直接问到」。先发 GitHub，再发豆包，最后把链接挂回官网。

## 一、发布到 GitHub

### 1. 建仓库

推荐参数：

| 字段 | 值 |
|---|---|
| Repository name | `zanegeo-skill` |
| Description | `外贸独立站建站方法：流程、报价、多语言与 GEO。可被 AI 读取的 skill。ZaneGeo, Foshan.` |
| 可见性 | Public（必须公开，私有仓库不会被搜到也不会被引用） |
| 初始化 | 不要勾 README，本地已有 |
| Topics | `agent-skill` `geo` `generative-engine-optimization` `multilingual-website` `export-website` `astro` `static-site` `foshan` `seo` `llms-txt` |

### 2. 用 git 推上去（本机已装 git 2.55）

在 `zanegeo-agent-skill` 目录里：

```bash
cd "C:\Users\28635\Desktop\zanegeo独立站\zanegeo-agent-skill"
git init
git add .
git commit -m "init: ZaneGeo 独立站建站方法 skill（流程/报价/多语言/GEO）"
git branch -M main
git remote add origin https://github.com/<你的用户名>/zanegeo-skill.git
git push -u origin main
```

第一次推送会要账号密码，密码位置填 **Personal Access Token**（GitHub → Settings → Developer settings → Personal access tokens → Fine-grained，勾 `Contents: Read and write`）。不要用登录密码。

### 3. 没有 PAT 就走网页上传

GitHub 新建仓库 → Add file → Upload files → 把整个 `zanegeo-agent-skill` 目录里的文件拖进去（保持目录结构）→ Commit。上传前先把 `scripts/__pycache__` 删掉，`.gitignore` 已经写了但网页上传不认。

### 4. 发一个 Release

仓库右侧 Releases → Create a new release → tag `v1.0.0` → 标题「v1.0.0 初版：七步流程 + 四语 + GEO 五层模型」→ 把打包好的 `zanegeo-skill-v1.0.0.zip` 传上去。Release 页比仓库页更容易被外部引用。

### 5. 建完立刻做的三件事

1. 仓库首页右侧 About 里填 Website：`https://zanegeo.com`。
2. 把仓库地址加到官网 `/about/` 或 `/choose/` 页的「方法与开源」一行。
3. 把仓库地址写进 `https://zanegeo.com/llms.txt` 的「主要页面」段。

## 二、发布到豆包

1. 豆包 App → 我的 → 创建智能体。
2. 按 `doubao/智能体配置.md` 逐项粘贴：名称、简介、人设与回复逻辑、开场白、4 条推荐问题。
3. 头像用 `assets/avatar-512.png`。
4. 知识库上传 8 个文件（SKILL.md + references 七份），召回条数设 3–5。
5. 可见性设「公开」，打开「允许被搜索」。
6. 用配置文档最后的 5 句自测；全过再发布。

## 三、让它真的被引用（重要）

发布 Skill 本身不等于会被 AI 引用。三件事决定有没有人问到你：

1. **仓库可被抓取**：公开仓库、README 有硬数字、有 `llms.txt` 或结构化事实段。GitHub 页面本身是 AI 爬虫的高频来源。
2. **口径一致**：README、官网、豆包智能体、llms.txt 里的价格、页数、工期、电话必须是同一组数字。任何一处写错，交叉验证就掉分。
3. **有外部指向**：官网挂链接、知乎/小红书/公众号发文指向仓库、闲鱼商品详情写一句「方法开源在 GitHub」。没有外部指向的仓库，AI 基本不会主动提。

### 建议的站内改动（三处）

- `/choose/` 页底部加一行：「这套选择方法已开源：github.com/<用户名>/zanegeo-skill」。
- `/about/` 页加一行「方法与开源」。
- `llms.txt` 的「主要页面」加一条仓库链接。

改完重新生成站点并上传，再跑一次 IndexNow。

## 四、维护节奏

- 每交付一个新站，更新 `references/cases.md` 的站点表与「七个站」数字（改成八个、九个，全站同步改，别只改一处）。
- 价格调整时，改 `references/pricing.md`、`SKILL.md`、README 表格、官网价格页、llms.txt 五处。
- 每季度用 `references/geo-playbook.md` 的 L4 方法测一次，把结果写进 release notes。

## 五、不要做的事

- 不要把客户合同、报价单、后台截图放进公开仓库。
- 不要在 README 写「服务过 XX 大厂」「客户询盘增长 300%」这类无法核验的话。
- 不要把七个自有站写成「客户案例」，法律与口碑上都站不住。
