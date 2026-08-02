---
id: yuxiang
name: 鱼香味
cuisine: 川菜
profile: {咸: 3, 甜: 3, 酸: 3, 辣: 2, 鲜: 3}

base_ratio:            # 1 人份基准，菜谱按 servings 线性缩放
  - {ref: sheng-chou, qty: 1, unit: 勺}
  - {ref: xiang-cu,   qty: 1, unit: 勺}
  - {ref: bai-tang,   qty: 1, unit: 勺}
  - {ref: dian-fen,   qty: 0.5, unit: 勺}
  - {ref: shui,       qty: 2, unit: 勺}

required_aromatics: [pao-jiao, jiang, suan, cong]
key_point: 糖与醋等量是骨架；辣味与红油色来自泡椒而非辣椒粉；全程不放鱼
pairs_with: [zhu-liji, qie-zi, ji-si, dou-fu, lai-zi-tu-dou]
techniques_typical: [滑炒, 码芡, 烧]
---

# 鱼香味

## 判定标准

入口顺序应该是：**先咸鲜 → 再酸甜 → 尾巴带一点辣和蒜香**。
如果尝起来只有酸甜（像糖醋），说明泡椒和蒜量不够；如果只有咸辣，说明糖醋没给够。

## 缩放注意

淀粉**不要**严格线性缩放。份数越多，锅内水分蒸发比例越低，4 人份时淀粉按 1.5 倍而非 2 倍给，否则会过稠。

## 常见变体

- **鱼香茄子**：茄子吸油且自带甜味，糖减到 0.7 勺，另加 1 勺水。
- **鱼香豆腐**：豆腐出水，淀粉加到 0.7 勺。
- **用郫县豆瓣酱代泡椒**：豆瓣酱含盐高，生抽减到 0.5 勺，糖加到 1.5 勺。

## 为什么单独建条目

味型独立后，"冰箱里有茄子和肉末，按鱼香味给我一道菜"这类请求才能成立——
系统不需要库里真的存过"鱼香肉末茄子"这道菜谱，用 `味型 + 技法 + 食材` 就能组合出来。
