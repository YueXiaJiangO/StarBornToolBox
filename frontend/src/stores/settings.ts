import { defineStore } from "pinia";
import { computed, ref, watch } from "vue";

// localStorage 里存的 key
const STORAGE_KEY = 'starborn-settings' 

// 主题模式：浅色 / 深色 / 跟随系统
export type ThemeMode = 'light' | 'dark' | 'system'

// 存进 localStorage 的设置形状
interface Settings {
    theme: ThemeMode
}

// 启动时读一次存储；没存过或值不合法，都退回默认值
function loadSettings(): Settings {
    const fallback: Settings = {
        theme: 'light'
    }
    try {
        const raw = localStorage.getItem(STORAGE_KEY)
        if (!raw) return fallback
        const saved = JSON.parse(raw)
        const t = saved.theme
        // 只认这三个值，其他（被手改坏 / 旧版本格式）一律退回默认
        return {
            theme: t === 'light' ||
            t === 'dark' ||
            t === 'system' ?
            t : fallback.theme
        }
    } catch {
        return fallback
    }
    
}

export const useSettingsStore = defineStore('settings', () => {
    const initial = loadSettings()
    const theme = ref<ThemeMode>(initial.theme)
    // 系统当前是否偏好深色：启动时问一次浏览器，之后靠下面的 change 事件更新
    const systemDark = ref(window.matchMedia('(prefers-color-scheme: dark)').matches)
    const mql = window.matchMedia('(prefers-color-scheme: dark)')
    mql.addEventListener('change', (e) => {
        systemDark.value = e.matches
    })
    // 实际生效的主题：theme 是 system 时看系统偏好，否则直接用用户选的
    const effectiveTheme = computed(() =>
        theme.value === "system"
        ? (systemDark.value ? 'dark' : 'light')
        : theme.value
    )
    // 把实际主题写到 <html> 的 class 上；style.css 和 Element Plus 的深色变量都认 html.dark
    function applyTheme() {
    document.documentElement.classList.toggle('dark', effectiveTheme.value === 'dark')
    }
    // 生效主题一变就重新应用（用户切换或系统偏好变化都会触发）
    watch(effectiveTheme, applyTheme)
    // 用户选的 theme 变了才存盘（存的是 theme，不是 effectiveTheme）
    watch([theme], ([value]) => {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
            theme: value
        }))
    })

    return {
        theme,
        effectiveTheme,
        applyTheme
    }
})