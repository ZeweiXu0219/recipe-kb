---
id: suanrong-xilanhua
name: 蒜蓉西兰花
aliases: [蒜香西兰花, 清炒西兰花]
cuisine: 家常
techniques: [焯水, 炒]
difficulty: 2
servings: 2
time:
  prep: 8
  cook: 6
  passive: 0
equipment: [炒锅, 汤锅, 菜刀]
attention: medium
tags: [快手, 清淡, 新手友好, 可与重口菜搭配]

components:
  - stage: 备菜
    items:
      - ref: xi-lan-hua
        qty: 350
        unit: g
        role: 主料
        prep: 撕小朵
        substitutes:
          - {ref: cai-hua, note: 焯水时间加 30 秒}
      - ref: suan
        qty: 5
        unit: 瓣
        role: 香料
        prep: 切末

  - stage: 预熟
    items:
      - ref: yan
        qty: 1
        unit: 小勺
        role: 调味
      - ref: shi-yong-you
        qty: 1
        unit: 小勺
        role: 调味

  - stage: 主烹
    items:
      - ref: shi-yong-you
        qty: 1
        unit: 勺
        role: 调味

  - stage: 调味
    items:
      - ref: hao-you
        qty: 1
        unit: 勺
        role: 调味
      - ref: yan
        qty: 0.5
        unit: 小勺
        role: 调味

steps:
  - order: 1
    stage: 备菜
    action: 撕小朵
    detail: "西兰花掰成入口大小；梗削去外层硬皮后切片一起用"
    duration: 5
    unit: min
    parallel_ok: true

  - order: 2
    stage: 备菜
    action: 切末
    detail: "蒜切末，分成两份"
    duration: 2
    unit: min
    parallel_ok: true

  - order: 3
    stage: 预熟
    action: 焯水
    heat: 大火
    detail: "水开后加 1 小勺盐、1 小勺油，下西兰花"
    duration: 90
    unit: s
    hands_on: 3          # 含烧水看护；烧水的空档可以去切别的菜
    signal: "颜色转为鲜亮翠绿、梗能被筷子轻松扎入即捞出，立刻过凉水"
    parallel_ok: true

  - order: 4
    stage: 爆香
    action: 煸
    heat: 中小火
    detail: "锅中下油，先下一半蒜末"
    duration: 30
    unit: s
    signal: "蒜末边缘变金黄、蒜香明显，不能变褐"
    parallel_ok: false

  - order: 5
    stage: 主烹
    action: 炒
    heat: 大火
    detail: "沥干的西兰花下锅翻炒"
    duration: 60
    unit: s
    signal: "表面无明显水珠、蒜末均匀裹住菜"
    parallel_ok: false

  - order: 6
    stage: 调味
    action: 拌
    heat: 大火
    detail: "加蚝油和盐，翻匀"
    duration: 20
    unit: s
    signal: "尝一口再决定要不要补盐——蚝油本身很咸"
    parallel_ok: false

  - order: 7
    stage: 收尾
    action: 拌
    heat: 关火
    detail: "撒剩下一半生蒜末，翻两下装盘"
    duration: 10
    unit: s
    signal: "关火后再放，保留生蒜的冲香"
    parallel_ok: false

troubleshooting:
  - symptom: 颜色发黄发暗
    cause: 焯水太久，或焯完没过凉水
    fix: 严格 90 秒内捞出，立刻过凉水断热
  - symptom: 出水、菜泡在汤里
    cause: 焯水后没沥干就下锅
    fix: 捞出后沥 2 分钟，或用厨房纸吸一下
  - symptom: 发苦
    cause: 蒜末炒过头
    fix: 爆香用中小火，金黄就下一步；两段蒜法更保险
---

# 蒜蓉西兰花

## 这道菜在库里的作用

它是 `attention: medium` 的典型，前 3 步 `parallel_ok: true`——
**烧水和焯水的窗口正好可以用来做另一道菜的备菜**，是多菜并行时的理想搭档。

和鱼香肉丝同桌时，调度器应该给出：烧水 → 等水开时切肉丝上浆 → 焯西兰花 →
腌肉的 15 分钟里切完所有配菜 → 先炒鱼香肉丝（`attention: high`，需独占）→ 再炒西兰花。

## 两段蒜

蒜分两次放：一半爆香出熟蒜的甜香，一半关火后撒入保留生蒜的辛冲。
这个技巧可以直接迁移到蒜蓉粉丝虾、蒜香排骨、拍黄瓜。

## 一人份

所有用量减半，但焯水时间不变——焯水时长取决于食材厚度，不是分量。
这是一个 `servings` 缩放**不能无脑线性应用到 steps 的**例子。
