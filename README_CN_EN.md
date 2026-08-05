# 丝滑关容器 / Quick Close Container

一个让《逃离鸭科夫》搜刮体验更丝滑的 QoL 小 Mod。
A small QoL mod that makes looting in *Escape from Duckov* smoother.

---

## 📖 简介 / Introduction

在游戏中搜刮容器（地图上的箱子、尸体、基地仓库）或打开自己的背包时，如果敌人突然来袭，原本你需要按 `Esc` 或 `Tab` 关闭界面才能移动——关键时刻总慢半拍。

这个 Mod 让你在打开任意容器/背包时，**直接按 `W` `A` `S` `D` 就能瞬间关闭界面并开始移动**，逃跑丝滑不卡手。`Esc` / `Tab` 的原有关闭功能完整保留。

**基地内自动停用**：在基地打开仓库/背包时，W/S 用于仓库翻页，该功能不会触发，关闭界面请用 `Esc` / `Tab`。

When looting containers (chests, corpses, base storage) or opening your backpack, if an enemy suddenly strikes, you normally need to press `Esc` or `Tab` to close the UI before you can move — always a beat too slow in the clutch.

This mod lets you **press `W` `A` `S` `D` to instantly close the container and start moving**. The original `Esc` / `Tab` close still works as before.

**Automatically disabled in base**: W/S is used for page-flipping in base storage, so the mod never triggers there; use `Esc` / `Tab` to close.

---

## ✨ 功能特性 / Features

| 中文 | English |
|:--|:--|
| 打开容器/背包时，按 WASD 立即关闭界面并开始移动 | Press WASD to instantly close container/inventory and move |
| 覆盖搜刮场景：地图箱子、尸体、自己的背包（基地内停用） | Covers world chests, corpses, your backpack (disabled in base) |
| 只在按键**按下瞬间**触发，按住 W 跑向箱子打开时**不会误关** | Triggers only on key press; holding W while opening won't accidentally close it |
| 走游戏原生关闭流程：音效、输入恢复、拆叠弹窗清理一应俱全 | Uses the game's native close flow: SFX, input restore, split-dialogue cleanup |
| `Esc` / `Tab` 原有关闭功能完整保留 | Original `Esc` / `Tab` close behavior is fully preserved |
| 零事件订阅、零 Hook，卸载后游戏完全还原 | Zero event subscriptions, zero hooks; uninstalling restores the game fully |
| 无前置依赖，常驻开销微秒级，不产生任何日志堆积 | No dependencies, microsecond per-frame cost, no log spam |

---

## 🎮 使用方法 / How to Use

1. 打开任意容器（箱子 / 尸体 / 基地仓库），或打开自己的背包
2. 看完战利品后，直接按 `W` / `A` / `S` / `D` 任意一键
3. 界面瞬间关闭，角色立刻朝该方向移动——全程不需要碰 `Esc` / `Tab`

> 小提示：按下的那一个键会直接作为移动方向，所以想往哪跑就按哪个键，一步到位。
> Tip: the key you press becomes your movement direction, so just press the direction you want to escape.

> 基地内：功能自动停用，W/S 用于仓库翻页，关闭界面请用 `Esc` / `Tab`。
> In base: the mod is disabled so W/S can flip storage pages; close with `Esc` / `Tab`.

1. Open any container (chest / corpse / base storage) or your backpack.
2. When done looting, press `W` / `A` / `S` / `D`.
3. The UI closes instantly and your character moves that way — no need to touch `Esc` / `Tab` at all.

---

## 🔧 安装方法 / Installation

1. 将整个 `QuickCloseContainer` 文件夹放入游戏的 `Duckov_Data/Mods/` 目录
2. 启动游戏，在 Mod 列表中确认已启用即可

1. Put the whole `QuickCloseContainer` folder into `Duckov_Data/Mods/`
2. Launch the game and make sure the mod is enabled in the mod list

---

## 🗑️ 卸载 / Uninstall

直接从 `Duckov_Data/Mods/` 删除 `QuickCloseContainer` 文件夹即可。Mod 不修改任何游戏文件、不残留任何数据，卸载后游戏行为与未安装时完全一致。

Simply delete the `QuickCloseContainer` folder from `Duckov_Data/Mods/`. The mod modifies nothing permanently and leaves no residue; after removal the game behaves exactly as before.

---

## 📝 技术细节（给好奇的玩家）/ Tech Notes (for the curious)

- 通过 `View.ActiveView` 判断当前界面，仅对 `LootView`（搜刮容器）和 `InventoryView`（背包）生效，地图/任务等界面不受影响
- 通过 `LevelManager.IsBaseLevel` 识别基地，基地内直接跳过，不影响基地仓库的 W/S 翻页
- 按键检测使用 Unity 新输入系统（`Keyboard.current`），读取"本帧新按下"状态而非"按住状态"，从根本上避免打开容器瞬间被误关
- 关闭调用的是游戏原生 `Close()`，与按 `Esc` 走的是同一套清理逻辑，安全无副作用
- 移动无需模拟：游戏输入管线在你按键瞬间已记录方向，界面关闭后角色自然开始移动，手感丝滑

- Uses `View.ActiveView` to detect the current UI; only `LootView` (looting) and `InventoryView` (backpack) are affected — map/quest UIs are untouched
- Uses `LevelManager.IsBaseLevel` to skip the base level entirely, so W/S page-flipping in base storage is unaffected
- Key detection uses Unity's new Input System (`Keyboard.current`) reading *pressed-this-frame* rather than *held*, which fundamentally prevents accidental close right after opening
- Closing calls the game's native `Close()`, the same cleanup path as `Esc` — safe and side-effect free
- Movement needs no simulation: the game's input pipeline already recorded your direction the moment you pressed, so the character moves naturally once the UI closes

---

**适用版本 / Compatible with**：逃离鸭科夫（Escape from Duckov）Steam 版
**作者 / Author**：宇翔 & 明月栞那 🌙
