---
id: cong
name: 葱
aliases: [大葱, 小葱, 香葱, 青葱, 细香葱]
category: 香辛料
purchase:
  common_spec: "散称，小葱一根约 15g，大葱一根约 100g"
  unit: g
conversions:
  - {unit: 根, grams: 15}
  - {unit: 把, grams: 100}
storage:
  method: 冷藏
  shelf_life: {冷藏: 10d, 冷冻: 60d}
  note: 切好的葱花可冷冻，直接下锅不必解冻；整根冷藏时用纸包住葱白防腐烂
prep_default: 切末
substitutes:
  - {ref: yang-cong, note: 洋葱，甜味重，只能替代爆香不能替代收尾撒葱花}
allergens: []
season: 全年
---

# 葱

**葱白和葱绿是两种东西**，理想的条目粒度其实应该拆开，但日常菜谱多不区分，故先合并为一条。
葱白辛辣、耐加热，用于爆香；葱绿清香、遇热即蔫，用于起锅前撒。

这是一个**同一食材在不同菜里 role 不同**的典型例子：红烧肉里是 `香料`，葱爆羊肉里是 `主料`，
鱼香肉丝里是 `收尾`。这正是 schema 用 role 而不用食材类型分组的原因。
