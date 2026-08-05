using Duckov.UI;
using UnityEngine;
using UnityEngine.InputSystem;

namespace QuickCloseContainer
{
    /// <summary>
    /// 丝滑关容器：打开容器/背包时，按 WASD 立即关闭界面并开始移动。
    /// Esc / Tab 的原有关闭功能不受影响。
    /// </summary>
    public class ModBehaviour : Duckov.Modding.ModBehaviour
    {
        private const string LOG_TAG = "[QuickCloseContainer]";

        protected override void OnAfterSetup()
        {
            Debug.Log(LOG_TAG + " 已加载！打开容器/背包时按 WASD 即可关闭并移动");
        }

        private void Update()
        {
            // 暂停菜单打开时不管
            if (GameManager.Paused) return;
            // 场景加载中不管
            if (SceneLoader.IsSceneLoading) return;
            // 基地内不管：基地仓库用 W/S 翻页，不应触发关闭/移动
            if (LevelManager.Instance != null && LevelManager.Instance.IsBaseLevel) return;

            // 只处理容器类界面：搜刮容器(LootView) / 自己背包(InventoryView)
            View activeView = View.ActiveView;
            if (activeView == null) return;
            if (!(activeView is LootView) && !(activeView is InventoryView)) return;

            // 只在“这一帧新按下”时触发：
            // 防止“按住W跑向箱子→按E打开→W还是按着的→刚打开就被关掉”的误触
            if (!WasdPressedThisFrame()) return;

            activeView.Close();
        }

        private static bool WasdPressedThisFrame()
        {
            Keyboard kb = Keyboard.current;
            if (kb == null) return false;
            return kb.wKey.wasPressedThisFrame
                || kb.aKey.wasPressedThisFrame
                || kb.sKey.wasPressedThisFrame
                || kb.dKey.wasPressedThisFrame;
        }
    }
}
