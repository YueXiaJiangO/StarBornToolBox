//Vue 程序入口
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { router } from './router'
import { useSettingsStore } from './stores/settings'
// 引入 Element Plus UI 库 https://element-plus.org/zh-CN/guide/quickstart.html
import ElementPlus from 'element-plus' 
import 'element-plus/dist/index.css'
// Element Plus 的深色变量（只在 html.dark 下生效）
import 'element-plus/theme-chalk/dark/css-vars.css'
import './style.css'
// @ts-ignore - Vite's vue-tsc setup provides the Vue component declarations at runtime.
import App from './App.vue'

const pinia = createPinia()
const app = createApp(App)

app.use(ElementPlus)
app.use(pinia)
app.use(router)
// Pinia 装好之后才能拿 store；在挂载前应用主题，避免页面先闪一下浅色
const settings = useSettingsStore()
    settings.applyTheme()
app.mount('#app')