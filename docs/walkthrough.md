# 走查示例（虚构）：同一段中文怎样走完两阶段

> 本页全部内容为虚构示例，仅用于展示规则如何落地，不对应任何真实项目、产品、稿件或数据。

## 源文（虚构）

> 在线自适应流程中，团队在每次治疗前采集锥形束 CT，据此重算剂量。若发现靶区覆盖不足，系统会提示物理师复核计划。与小样本回顾相比，该流程可能将计划调整时间缩短约 30%，但尚需前瞻性研究确认。

任务说明：翻译为英文，用于一份英文幻灯片的口播稿。听众为熟悉放射治疗的物理师与临床医生，现场讲。

## 第一阶段：通用译文

按 `theory.md` 与 `techniques.md` 完成：

> In the online adaptive workflow, the team acquires a cone-beam CT before each treatment and recalculates the dose from it. If target coverage is found to be insufficient, the system prompts the medical physicist to review the plan. Compared with a small retrospective review, the workflow may shorten plan adaptation time by about 30%, but prospective studies are still needed to confirm this.

判断依据（对应 `terminology.md` 与 `techniques.md`）：

- **在线自适应 → online ART**。属于本表的推荐写法，正式材料全稿统一；本段后续用 the workflow 回指，不再重复全称，也不混用 online adaptive radiotherapy。
- **锥形束 CT → cone-beam CT (CBCT)**。首次出现给全称，同稿后续可用缩写。
- **重算剂量 → recalculate the dose**。与 `dose recalculation` 是词形关系，不算换词；不写成 dose calculation。
- **可能将……缩短约 30%**：保留 `may` 与 `about 30%` 的情态和约数属性，不写成 `shortens` 或精确的 30%。
- **尚需前瞻性研究确认**：保留结论的边界，不弱化成泛泛的「有待验证」。
- **recalculates the dose from it** 的 it 指 CBCT，先确认了先行词再保留代词。

## 第二阶段：口播稿加工

依 `speech.md`，以通用译文为基础，按听众与现场讲述加工（不改事实与主张力度）：

> [Slide 1]
> Before each treatment in the online adaptive workflow, the team takes a cone-beam CT and recalculates the dose from it. If target coverage is too low, the system asks the medical physicist to review the plan.
> [Slide 2]
> Compared with a small retrospective review, this may cut plan adaptation time by about 30 percent. Prospective studies still need to confirm that.

改了什么、为什么：

- `If target coverage is found to be insufficient` → `If target coverage is too low`：口头更直接，条件与主体不变。
- `prompts ... to review` → `asks ... to review`：口语动词，动作对象不变。
- `prospective studies still need to confirm that` 放在句尾单独成句，让保留边界这一层在听觉上落地；`that` 回指前句结论。
- 金额、数字、单位未涉及；`about 30 percent` 的约数属性保留，未新增任何事实。

## 辅助脚本能查与不能查

把上面这份口播稿存为 `script.txt` 后：

```powershell
python scripts/lint_speech.py script.txt --source 源文.txt
```

脚本会回报页码结构、近似词数、是否出现术语表中的候选表达（如 `cone-beam CT`、`CBCT`、`dose recalculation`）。它**不会**告诉你 `too low` 是否与 `insufficient` 等价、`asks` 是否改变了原意、`that` 的回指是否清楚——这些仍按上面的判断逐条人工回查。

## 两个压缩过头的反例

1. `Original series intact`：只说「没被破坏」，没说「还看得见」。若源意是后者，应写成 `All original series stay visible`。
2. `Five independent options` 后面漏掉「可多选」：这是功能而非修饰，应补 `Pick any combination`。

反例说明的是同一件事：压缩时先查否定、情态、主体、条件与限定、比较基准、先行词这六项有没有被删掉，再去数字数。
