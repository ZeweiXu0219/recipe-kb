#!/usr/bin/env python3
"""
菜谱知识库校验 + 下游功能冒烟测试

用途有二：
1. 校验所有条目是否符合 _schema.md（受控词表、引用完整性、无"适量"等）
2. 用真实条目跑通两个核心下游功能，证明 schema 的字段确实够用：
   - 购物清单合并（跨菜谱、跨单位归一化）
   - 多菜并行时间线

用法：  python3 validate.py [菜谱id ...]
不传参数时默认用库里全部菜谱做演示。
"""

import sys, os, re, glob
import yaml

ROOT = os.path.dirname(os.path.abspath(__file__))

# ---------- 受控词表（须与 _schema.md 第 1 节保持一致）----------
ROLES = {"主料", "辅料", "香料", "腌料", "调味", "芡汁", "收尾"}
STAGES = ["前置", "备菜", "腌制", "预熟", "爆香", "主烹", "调味", "收汁", "收尾"]
TECHNIQUES = {
    "焯水", "汆", "泡发", "走油", "上浆", "码芡", "腌制", "飞水",
    "炒", "滑炒", "爆", "煸", "干煸", "炝", "煎", "炸", "烧", "红烧",
    "焖", "炖", "煮", "蒸", "烤", "卤", "拌", "烩",
    "勾芡", "收汁", "淋明油", "炝油",
}
CUTS = {"切丝", "切片", "切丁", "切块", "切段", "切末", "滚刀块", "剁碎",
        "拍碎", "改花刀", "去皮", "去籽", "去根", "撕小朵", "整只", "逆纹切丝"}
HEATS = {"大火", "中火", "中小火", "小火", "微火", "关火", "余温"}
ATTENTION = {"high", "medium", "low"}
CATEGORIES = {"肉禽", "水产", "蔬菜", "菌菇", "蛋奶", "豆制品", "主食",
              "干货", "香辛料", "调味料", "油脂"}
VOLUME_UNITS = {"勺": 15.0, "小勺": 5.0, "碗": 250.0}   # → ml
BANNED = ["适量", "少许", "一点点", "若干"]
NOT_SHOPPABLE = {"shui"}          # 不进购物清单

errors, warnings = [], []


def load(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", txt, re.S)
    if not m:
        errors.append(f"{os.path.basename(path)}: 缺少 YAML frontmatter")
        return None, ""
    try:
        return yaml.safe_load(m.group(1)), m.group(2)
    except yaml.YAMLError as e:
        errors.append(f"{os.path.basename(path)}: YAML 解析失败 {e}")
        return None, ""


def load_all(sub):
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, sub, "*.md"))):
        data, body = load(p)
        if data is None:
            continue
        fid = os.path.splitext(os.path.basename(p))[0]
        if data.get("id") != fid:
            errors.append(f"{sub}/{fid}.md: id 字段 ({data.get('id')}) 与文件名不一致")
        out[fid] = {"data": data, "body": body, "path": p}
    return out


# ---------- 载入 ----------
ING = load_all("ingredients")
FLA = load_all("flavors")
REC = load_all("recipes")


# ---------- 校验 ----------
def check_ingredients():
    for k, v in ING.items():
        d = v["data"]
        if d.get("category") not in CATEGORIES:
            errors.append(f"ingredients/{k}: category '{d.get('category')}' 不在词表内")
        if not d.get("aliases"):
            warnings.append(f"ingredients/{k}: 无 aliases，购物清单归一化可能漏匹配")
        st = d.get("storage") or {}
        if not st.get("shelf_life"):
            warnings.append(f"ingredients/{k}: 无 shelf_life，冰箱管理无法告警")
        for s in (d.get("substitutes") or []):
            if isinstance(s, dict) and s.get("ref") not in ING:
                warnings.append(f"ingredients/{k}: 替代品 '{s.get('ref')}' 尚无条目（软引用，可暂缺）")


def check_flavors():
    for k, v in FLA.items():
        for it in (v["data"].get("base_ratio") or []):
            if it.get("ref") not in ING:
                errors.append(f"flavors/{k}: base_ratio 硬引用 '{it.get('ref')}' 不存在")
            if it.get("unit") in VOLUME_UNITS or it.get("unit") in {"g", "ml"}:
                pass
            else:
                errors.append(f"flavors/{k}: 单位 '{it.get('unit')}' 不在词表内")


def check_recipes():
    for k, v in REC.items():
        d, body = v["data"], v["body"]

        for t in (d.get("techniques") or []):
            if t not in TECHNIQUES:
                errors.append(f"recipes/{k}: technique '{t}' 不在词表内")
        if d.get("attention") not in ATTENTION:
            errors.append(f"recipes/{k}: attention '{d.get('attention')}' 不在词表内")
        if not isinstance(d.get("difficulty"), int) or not 1 <= d["difficulty"] <= 5:
            errors.append(f"recipes/{k}: difficulty 必须是 1-5 的整数")
        if d.get("flavor_profile") and d["flavor_profile"] not in FLA:
            errors.append(f"recipes/{k}: flavor_profile '{d['flavor_profile']}' 不存在")

        comp_stages, step_stages = set(), set()

        for c in (d.get("components") or []):
            st = c.get("stage")
            if st not in STAGES:
                errors.append(f"recipes/{k}: components stage '{st}' 不在词表内")
            comp_stages.add(st)
            if c.get("use_flavor") and c["use_flavor"] not in FLA:
                errors.append(f"recipes/{k}: use_flavor '{c['use_flavor']}' 不存在")
            for it in (c.get("items") or []):
                if it.get("ref") not in ING:
                    errors.append(f"recipes/{k}: 硬引用食材 '{it.get('ref')}' 无条目")
                if it.get("role") not in ROLES:
                    errors.append(f"recipes/{k}: role '{it.get('role')}' 不在词表内")
                if it.get("prep") and it["prep"] not in CUTS:
                    errors.append(f"recipes/{k}: prep '{it['prep']}' 不在刀工词表内")
                if not isinstance(it.get("qty"), (int, float)):
                    errors.append(f"recipes/{k}: '{it.get('ref')}' 的 qty 不是数字")

        has_blocking = False
        for s in (d.get("steps") or []):
            step_stages.add(s.get("stage"))
            if s.get("stage") not in STAGES:
                errors.append(f"recipes/{k}: steps stage '{s.get('stage')}' 不在词表内")
            if "parallel_ok" not in s:
                errors.append(f"recipes/{k}: step {s.get('order')} 缺 parallel_ok")
            if s.get("parallel_ok") is False:
                has_blocking = True
            if s.get("heat") and s["heat"] not in HEATS:
                errors.append(f"recipes/{k}: heat '{s['heat']}' 不在词表内")
            if not s.get("signal") and s.get("stage") in {"主烹", "爆香", "收汁", "预熟", "腌制"}:
                warnings.append(f"recipes/{k}: step {s.get('order')}（{s.get('stage')}）缺 signal，新手无判断依据")

        if d.get("attention") == "high" and not has_blocking:
            errors.append(f"recipes/{k}: attention=high 但没有任何 parallel_ok=false 的步骤")

        missing = comp_stages - step_stages
        if missing:
            errors.append(f"recipes/{k}: 有食材但无对应步骤的阶段 {sorted(missing)}")

        for b in BANNED:
            if b in yaml.dump(d, allow_unicode=True):
                errors.append(f"recipes/{k}: frontmatter 中出现禁用词 '{b}'")


# ---------- 下游功能 1：购物清单合并 ----------
def to_grams(ref, qty, unit):
    """把任意单位归一化为克。返回 (grams, 说明) 或 (None, 原因)"""
    d = ING[ref]["data"]
    if unit == "g":
        return qty, None
    if unit == "kg":
        return qty * 1000, None
    convs = {c["unit"]: c for c in (d.get("conversions") or [])}
    if unit in convs:
        c = convs[unit]
        if "grams" in c:
            return qty * c["grams"], None
        if "ml" in c:            # 只有 ml 的，按 1ml≈1g 近似
            return qty * c["ml"], "按 1ml≈1g 近似"
    if unit == "ml":
        return qty, "按 1ml≈1g 近似"
    if unit in VOLUME_UNITS:     # 词表兜底：勺→ml→g
        return qty * VOLUME_UNITS[unit], "按全局勺换算 + 1ml≈1g 近似"
    return None, f"无 '{unit}' 换算"


def shopping_list(recipe_ids, servings_override=None):
    agg = {}
    notes = []
    for rid in recipe_ids:
        d = REC[rid]["data"]
        scale = 1.0
        if servings_override:
            scale = servings_override / d["servings"]
        for c in (d.get("components") or []):
            items = list(c.get("items") or [])
            if c.get("use_flavor"):        # 味型配比按份数展开
                fl = FLA[c["use_flavor"]]["data"]
                for it in fl["base_ratio"]:
                    items.append({**it, "qty": it["qty"] * d["servings"]})
                notes.append(f"{rid}: 碗汁按味型 {c['use_flavor']} × {d['servings']} 人份展开")
            for it in items:
                ref = it["ref"]
                if ref in NOT_SHOPPABLE:
                    continue
                g, note = to_grams(ref, it["qty"] * scale, it["unit"])
                if g is None:
                    notes.append(f"⚠ {rid}/{ref}: {note}")
                    continue
                agg.setdefault(ref, {"g": 0.0, "from": []})
                agg[ref]["g"] += g
                agg[ref]["from"].append(f"{rid} {it['qty'] * scale:g}{it['unit']}")
    return agg, notes


# ---------- 下游功能 2：多菜并行时间线 ----------
def to_minutes(s):
    dur, unit = s.get("duration"), s.get("unit")
    if dur is None:
        return 0.0
    return dur / 60.0 if unit == "s" else float(dur)


def hands_on(s):
    """人手实际占用分钟数。未标 hands_on 时退化为 duration。"""
    return float(s["hands_on"]) if s.get("hands_on") is not None else to_minutes(s)


def schedule(recipe_ids):
    """
    时间轴以「开始备菜」为 T0。

    规则：
      1) stage=前置 的长时处理（泡发/解冻）不占备菜时间，单独列为"提前 X 分钟要做的事"
      2) 其余 parallel_ok=true 的步骤按 hands_on 串行占用人手；
         duration > hands_on 的差额是等待窗口，后续步骤可以填进去（不累加）
      3) 有等待的步骤要在其 ready 时刻前完成后续依赖 → 记录 ready 时刻并校验
      4) parallel_ok=false 的步骤独占灶台；attention=high 的菜先炒（锅气足、要趁热上桌）
    """
    ahead, prep, blocking = [], [], []
    for rid in recipe_ids:
        d = REC[rid]["data"]
        for c in (d.get("components") or []):
            for it in (c.get("items") or []):
                if it.get("prerequisite"):
                    p = it["prerequisite"]
                    ahead.append((rid, it["ref"], p["action"], float(p["duration"])))
        for s in (d.get("steps") or []):
            if s.get("stage") == "前置":
                continue                      # 已由 prerequisite 表达，不重复计入
            (prep if s.get("parallel_ok") else blocking).append((rid, s))

    order = sorted(recipe_ids, key=lambda r: (REC[r]["data"]["attention"] != "high"))
    timeline, t, ready_checks = [], 0.0, []

    for rid, ref, action, dur in sorted(ahead, key=lambda x: -x[3]):
        timeline.append((-dur, f"[提前·可离开] {ING[ref]['data']['name']}{action}，需 {dur:.0f} 分钟 — 给《{REC[rid]['data']['name']}》"))

    for rid, s in sorted(prep, key=lambda x: (order.index(x[0]), x[1]["order"])):
        h, wall = hands_on(s), to_minutes(s)
        wait = wall - h
        tag = f"（动手 {h:.0f} 分，之后静置 {wait:.0f} 分可去干别的）" if wait > 0.5 else f"（{h:.0f} 分）"
        timeline.append((t, f"[备菜] {REC[rid]['data']['name']}｜{s['action']}：{s.get('detail','')}{tag}"))
        if wait > 0.5:
            ready_checks.append((f"{REC[rid]['data']['name']}·{s['action']}", t + wall))
        t += h

    cook_start = t
    for name, ready_at in ready_checks:
        if ready_at > cook_start:
            timeline.append((cook_start, f"⚠ {name} 要到 T+{ready_at:.0f} 分才就绪，比开火时间晚，需调整顺序"))
            cook_start = max(cook_start, ready_at)
    t = cook_start

    for rid in order:
        d = REC[rid]["data"]
        marks = sorted([(s, to_minutes(s)) for r, s in blocking if r == rid],
                       key=lambda x: x[0]["order"])
        if marks:
            timeline.append((t, f"── 开火炒《{d['name']}》（attention={d['attention']}，独占灶台）──"))
        for s, m in marks:
            sig = f"｜看到：{s['signal']}" if s.get("signal") else ""
            heat = s.get("heat") or ""
            timeline.append((t, f"    {heat} {s['action']}：{s.get('detail','')}（{m:.1f} 分）{sig}"))
            t += m
    return timeline, cook_start, t


# ---------- 主流程 ----------
def main():
    check_ingredients(); check_flavors(); check_recipes()

    print("=" * 68)
    print("① Schema 校验")
    print("=" * 68)
    print(f"食材 {len(ING)} 条 / 味型 {len(FLA)} 条 / 菜谱 {len(REC)} 条")
    if errors:
        print(f"\n✗ 错误 {len(errors)} 条：")
        for e in errors:
            print("   -", e)
    else:
        print("\n✓ 无错误：受控词表、硬引用、必填字段全部通过")
    if warnings:
        print(f"\n! 提醒 {len(warnings)} 条（软引用/建议项，不阻塞）：")
        for w in warnings[:12]:
            print("   -", w)
        if len(warnings) > 12:
            print(f"   … 另有 {len(warnings) - 12} 条")

    rids = sys.argv[1:] or sorted(REC.keys())
    rids = [r for r in rids if r in REC]
    if not rids:
        return 1 if errors else 0

    names = "、".join(REC[r]["data"]["name"] for r in rids)
    print("\n" + "=" * 68)
    print(f"② 购物清单合并 — 点了：{names}")
    print("=" * 68)
    agg, notes = shopping_list(rids)
    by_cat = {}
    for ref, v in agg.items():
        by_cat.setdefault(ING[ref]["data"]["category"], []).append((ref, v))
    for cat in sorted(by_cat):
        print(f"\n【{cat}】")
        for ref, v in sorted(by_cat[cat], key=lambda x: -x[1]["g"]):
            d = ING[ref]["data"]
            src = " + ".join(v["from"])
            print(f"  {d['name']:<6} {v['g']:>7.1f} g   ← {src}")
    if notes:
        print("\n  说明：")
        for n in notes:
            print("   -", n)

    print("\n" + "=" * 68)
    print(f"③ 多菜并行时间线 — {names}")
    print("=" * 68)
    tl, cook_start, total = schedule(rids)
    for t, txt in tl:
        tag = f"T{t:+.0f}分" if t < 0 else f"T+{t:.0f}分"
        print(f"  {tag:>8}  {txt}")
    pre = max([-t for t, _ in tl if t < 0] + [0])
    print(f"\n  备菜 {cook_start:.0f} 分 → 灶上 {total - cook_start:.0f} 分 → 共 {total:.0f} 分钟上桌")
    if pre:
        print(f"  另需提前 {pre:.0f} 分钟做前置（泡发等），可在做别的事时挂着")
    dinner = 18 * 60 + 30
    hm = lambda m: f"{int(m) // 60:02d}:{int(m) % 60:02d}"
    print(f"  想 18:30 开饭 → {hm(dinner - total - pre)} 泡上木耳，"
          f"{hm(dinner - total)} 开始备菜，{hm(dinner - (total - cook_start))} 开火")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
