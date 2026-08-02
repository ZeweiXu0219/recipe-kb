---
id: yuxiang-rousi
name: 鱼香肉丝
aliases: [鱼香丝]
cuisine: 川菜
flavor_profile: yuxiang
techniques: [上浆, 滑炒, 码芡]
difficulty: 3
servings: 2
time:
  prep: 20
  cook: 8
  passive: 120
equipment: [炒锅, 菜刀, 碗]
attention: high
tags: [下饭, 家常, 无需特殊厨具]

components:
  - stage: 前置
    items:
      - ref: hei-mu-er
        qty: 15
        unit: g
        role: 辅料
        prep: 撕小朵
        prerequisite: {action: 泡发, duration: 120, unit: min}
        optional: true

  - stage: 腌制
    items:
      - ref: zhu-liji
        qty: 250
        unit: g
        role: 主料
        prep: 逆纹切丝
        substitutes:
          - {ref: ji-xiong-rou, note: 更柴，需另加半个蛋清上浆}
      - ref: sheng-chou
        qty: 1
        unit: 小勺
        role: 腌料
      - ref: liao-jiu
        qty: 1
        unit: 小勺
        role: 腌料
      - ref: dian-fen
        qty: 1
        unit: 小勺
        role: 腌料
      - ref: shi-yong-you
        qty: 1
        unit: 小勺
        role: 腌料

  - stage: 备菜
    items:
      - ref: hu-luo-bo
        qty: 80
        unit: g
        role: 辅料
        prep: 切丝
      - ref: qing-jiao
        qty: 60
        unit: g
        role: 辅料
        prep: 切丝
        optional: true

  - stage: 爆香
    items:
      - ref: pao-jiao
        qty: 30
        unit: g
        role: 香料
        prep: 剁碎
        substitutes:
          - {ref: pi-xian-dou-ban, note: 用 1 勺，更咸更厚重，糖需相应加半勺}
      - ref: jiang
        qty: 10
        unit: g
        role: 香料
        prep: 切末
      - ref: suan
        qty: 4
        unit: 瓣
        role: 香料
        prep: 切末

  - stage: 备菜
    use_flavor: yuxiang        # 碗汁：配比与用量从味型条目继承，按 servings 缩放

  - stage: 收尾
    items:
      - ref: cong
        qty: 1
        unit: 根
        role: 收尾
        prep: 切末

steps:
  - order: 1
    stage: 前置
    action: 泡发
    detail: "干木耳冷水泡发，泡开约 5 倍体积；赶时间可用 40℃ 温水泡 30 分钟"
    duration: 120
    unit: min
    hands_on: 2          # 只需 2 分钟动手，其余 118 分钟人可完全离开
    parallel_ok: true

  - order: 2
    stage: 腌制
    action: 上浆
    detail: "里脊逆纹切丝，加生抽、料酒、淀粉抓匀，最后封 1 小勺油"
    duration: 15
    unit: min
    hands_on: 3          # 抓匀 3 分钟，剩下 12 分钟是静置，可去切配菜
    signal: "抓到肉丝表面发黏、盘底无积水；封油后肉丝根根分开不粘连"
    parallel_ok: true

  - order: 3
    stage: 备菜
    action: 切丝
    detail: "胡萝卜、青椒、木耳切与肉丝同粗的丝；姜蒜切末，泡椒剁碎"
    duration: 8
    unit: min
    parallel_ok: true

  - order: 4
    stage: 备菜
    action: 拌
    detail: "按 flavors/yuxiang 的配比调好碗汁，搅到无淀粉沉底"
    duration: 2
    unit: min
    signal: "碗汁尝起来酸甜明显、微咸，静置后底部无白色沉淀"
    parallel_ok: true

  - order: 5
    stage: 主烹
    action: 滑炒
    heat: 大火
    detail: "锅烧到冒烟下油，转中火下肉丝快速划散"
    duration: 40
    unit: s
    signal: "肉丝全部变白、根根散开立刻盛出——此时约七成熟，后面还要回锅"
    parallel_ok: false

  - order: 6
    stage: 爆香
    action: 煸
    heat: 中小火
    detail: "余油下泡椒煸出红油，再下姜蒜末"
    duration: 30
    unit: s
    signal: "油变红、蒜香冒出即可，蒜末不能变褐"
    parallel_ok: false

  - order: 7
    stage: 主烹
    action: 炒
    heat: 大火
    detail: "下胡萝卜丝、木耳、青椒丝翻炒"
    duration: 60
    unit: s
    signal: "胡萝卜边缘变软、青椒颜色转深"
    parallel_ok: false

  - order: 8
    stage: 收汁
    action: 勾芡
    heat: 大火
    detail: "肉丝回锅，碗汁再搅一次后沿锅边淋入，快速翻匀"
    duration: 30
    unit: s
    signal: "汤汁由浑浊转透亮、能挂在肉丝上不流散，立刻关火"
    parallel_ok: false

  - order: 9
    stage: 收尾
    action: 拌
    heat: 关火
    detail: "撒葱末，翻两下装盘"
    duration: 10
    unit: s
    parallel_ok: false

troubleshooting:
  - symptom: 肉丝出水、炒成一坨
    cause: 锅温不够 / 一次下太多 / 上浆时肉本身带水
    fix: 锅烧到冒烟再下油；肉多分两批炒；切丝后先用厨房纸吸干表面水分
  - symptom: 汁挂不住，盘底一汪水
    cause: 碗汁淀粉沉底了，或勾芡时是小火
    fix: 碗汁下锅前必须再搅一次；勾芡全程大火
  - symptom: 发苦、发黑
    cause: 姜蒜末炒过头
    fix: 爆香转中小火，蒜末变金黄边缘就要下一步
  - symptom: 味道寡淡不像鱼香
    cause: 糖醋比例失衡，或漏了泡椒
    fix: 糖醋必须等量；泡椒是鱼香味的骨架，用豆瓣酱替代时要额外补半勺糖
---

# 鱼香肉丝

## 这道菜在教什么

三个可迁移到其他菜的技能：**上浆滑炒**（让瘦肉不柴）、**碗汁预调**（避免手忙脚乱）、**大火勾芡**（让汁挂住）。
学会后，宫保鸡丁、青椒肉丝、鱼香茄子的做法基本一致，只换味型和配菜。

## 新手最该注意的

整道菜从肉丝回锅到关火只有 **90 秒**，中途没有任何时间去调味或找东西。
所以第 4 步的碗汁必须提前调好放在灶边——这不是"建议"，是这道菜能不能成的分界线。

"鱼香"里没有鱼。这个味型源自川菜泡椒烧鱼的调味，糖醋等量是它的核心特征。

## 减量与替换

- 一人份：所有用量减半，碗汁按 `flavors/yuxiang` 的 1 人份基准取。
- 没有泡椒：用郫县豆瓣酱 1 勺，但豆瓣酱更咸，糖要加半勺找平。
- 没有木耳：可以省略，或换成同样脆口的莴笋丝、冬笋丝。
- 没有炒锅只有平底锅：肉丝分三批炒，否则铺不开一定出水。
