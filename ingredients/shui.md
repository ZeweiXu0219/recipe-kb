---
id: shui
name: 清水
aliases: [水, 温水, 凉白开]
category: 调味料
purchase:
  common_spec: "—"
  unit: ml
conversions:
  - {unit: 勺, ml: 15, grams: 15}
  - {unit: 碗, ml: 250, grams: 250}
storage:
  method: 常温
  shelf_life: {常温: 9999d}
  note: 不进入购物清单，校验脚本应将其排除
prep_default: null
substitutes:
  - {ref: gao-tang, note: 高汤，鲜味显著提升，可等量替换}
allergens: []
season: 全年
---

# 清水

建成条目是为了让碗汁配比能完整表达（"生抽1勺+醋1勺+水2勺"里的水必须有量）。

购物清单生成时按 `category: 调味料` + id 白名单排除，不要让"清水 60ml"出现在买菜清单上。
炖肉时**加热水不加冷水**：冷水会让肉纤维骤缩变柴。
