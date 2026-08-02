---
id: hei-mu-er
name: 黑木耳
aliases: [木耳, 云耳, 黑菜]
category: 干货
purchase:
  common_spec: "袋装干货 100g / 250g"
  unit: g
conversions:
  - {unit: 把, grams: 10}
rehydration:                    # 干货专有：泡发膨胀率
  ratio: 5                      # 10g 干木耳 ≈ 50g 泡发后
  method: 冷水
  duration: {冷水: 120min, 温水40C: 30min}
storage:
  method: 常温
  shelf_life: {常温: 365d, 泡发后冷藏: 1d}
  note: 泡发后必须当天吃完。长时间室温浸泡（超过 8 小时）可能产生米酵菌酸，此毒素高温无法破坏，务必冷藏泡发或缩短时间
prep_default: 撕小朵
substitutes:
  - {ref: wo-sun, note: 只替代脆口，风味不同}
allergens: []
season: 全年
---

# 黑木耳

**这个条目演示两件事：`rehydration` 字段和长时前置对调度的影响。**

菜谱里写 `qty: 15g`（干重），但用户看到的应该是"泡发后约 75 g"。膨胀率放在食材条目里，
所有用到木耳的菜谱都不必重复写。

调度上，木耳的 2 小时泡发是典型的 `passive` 时间：人可以完全走开，但必须**最先启动**。
系统排时间线时应该把它作为倒推起点——"想 18:30 开饭，16:30 就要泡上木耳"。

安全提示不是可选项：室温长时间浸泡的木耳有真实的中毒风险，这条 `note` 在生成做饭指导时应当主动提示，而不是等用户问。
