import { defineStore } from "pinia";
import { computed, ref, watch } from "vue";

// 主题模式：浅色 / 深色 / 跟随系统
export type ThemeMode = 'light' | 'dark' | 'system'
export const useSettingsStore = defineStore('settings', () => {
    const theme = ref<ThemeMode>('light')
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
    // 主题一变就重新应用（用户切换、系统偏好变化都会走到这里）
    watch(effectiveTheme, applyTheme)

    return {
        theme,
        effectiveTheme,
        applyTheme
    }
})

