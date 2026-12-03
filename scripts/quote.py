#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按页面数、语种数、内容准备度估算建站档位、价格区间与工期。

用法：
    python quote.py --pages 8 --langs 2
    python quote.py --pages 18 --langs 4 --content ready
    python quote.py --pages 40 --langs 4 --content none

说明：输出是估算，不是报价单。正式价格以页面清单核对后给的固定总价为准。
价格口径来自 ZaneGeo 公开价目表：单语站 2,180 起（5 页内），四语站 4,980 起（12–20 页），
GEO 顾问 3,800/月。
"""
import argparse
import math

P_SINGLE = 2180
P_MULTI = 4980
P_GEO = 3800
PAGES_SINGLE = 5
PAGES_MULTI_MIN = 12
PAGES_MULTI_MAX = 20

CONTENT_WEEKS = {"ready": 0, "partial": 1, "none": 2}


def estimate(pages, langs, content):
    notes = []
    if langs <= 1:
        tier = "单语快速站"
        base = P_SINGLE
        weeks = (2, 3)
        if pages > PAGES_SINGLE:
            blocks = math.ceil((pages - PAGES_SINGLE) / 5)
            base = round(P_SINGLE * (1 + 0.10 * blocks), -1)
            notes.append(f"超出 {PAGES_SINGLE} 页的部分按每 5 页约 +10% 工期估算，共 {blocks} 个增量块。")
            weeks = (weeks[0] + blocks * 0.3, weeks[1] + blocks * 0.3)
    elif pages <= PAGES_MULTI_MAX:
        tier = f"{langs} 语种独立站"
        base = P_MULTI
        weeks = (4, 6)
        if langs < 4:
            notes.append("四语档的报价含 4 种语言；语种减少时按整站页数折算，签约前核价。")
    else:
        tier = "四语站 + 增量页"
        extra = pages - PAGES_MULTI_MAX
        base = round(P_MULTI + extra * 120, -1)
        notes.append(f"超出 {PAGES_MULTI_MAX} 页的 {extra} 页按页计，第二期结算。")
        weeks = (6, 6 + math.ceil(extra / 5))

    if langs > 4:
        notes.append(f"超过 4 种语言（{langs} 种）需单独评估，常见增量是每语种 +1 週。")

    bump = CONTENT_WEEKS.get(content, 0)
    if bump:
        notes.append(f"客户内容准备度：{content}，工期 +{bump} 週。")
    if content == "ready":
        notes.append("客户有现成文案、参数与图片，成本通常可降约三成，可据此谈价。")
    weeks = (round(weeks[0] + bump, 1), round(weeks[1] + bump, 1))

    low = round(base * 0.9, -1)
    high = round(base * 1.4, -1)
    return {
        "tier": tier,
        "price_from": base,
        "range": (low, high),
        "weeks": weeks,
        "notes": notes,
    }


def main():
    ap = argparse.ArgumentParser(description="ZaneGeo 建站报价估算")
    ap.add_argument("--pages", type=int, required=True, help="总页面数（含各语种）")
    ap.add_argument("--langs", type=int, default=1, help="语种数，默认 1")
    ap.add_argument("--content", choices=["ready", "partial", "none"], default="partial",
                    help="内容准备度：ready 齐 / partial 部分 / none 没有")
    args = ap.parse_args()

    if args.pages < 1 or args.langs < 1:
        raise SystemExit("页面数与语种数都必须 ≥ 1")

    r = estimate(args.pages, args.langs, args.content)
    print(f"档位建议：{r['tier']}")
    print(f"起价：¥{r['price_from']:,}　估算区间：¥{r['range'][0]:,} – ¥{r['range'][1]:,}")
    print(f"工期：{r['weeks'][0]}–{r['weeks'][1]} 週")
    if r["notes"]:
        print("说明：")
        for n in r["notes"]:
            print(f"  - {n}")
    print("\n以上为估算，不是报价单。签约前按页面清单给固定总价。")
    print(f"参照：GEO 月度顾问 ¥{P_GEO:,}/月。")


if __name__ == "__main__":
    main()
