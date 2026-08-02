---
id: dian-fen
name: 淀粉
aliases: [生粉, 玉米淀粉, 太白粉, 芡粉, 土豆淀粉]
category: 调味料
purchase:
  common_spec: "袋装 200g / 400g"
  unit: g
conversions:
  - {unit: 勺, grams: 9}
  - {unit: 小勺, grams: 3}
storage:
  method: 常温
  shelf_life: {常温: 540d}
  note: 密封防潮，受潮结块后勾芡易起疙瘩
prep_default: null
substitutes:
  - {ref: mu-shu-dian-fen, note: 木薯淀粉，芡汁更透亮拉丝，冷后不返水}
allergens: []
season: 全年
---

# 淀粉

**玉米淀粉和土豆淀粉不完全等价**：土豆淀粉勾芡更透亮但冷后易返水，玉米淀粉更稳定、适合上浆。
家里只备一种的话选玉米淀粉。

注意勺→克的换算（1 勺 ≈ 9 g）和液体的 1 勺 = 15 ml 不同——淀粉是蓬松粉体，按体积换算会算多。
这正是 `conversions` 必须按食材单独定义、不能全局硬编码的原因。
