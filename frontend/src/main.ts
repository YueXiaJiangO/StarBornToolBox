//Vue 程序入口
import { createApp } from 'vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './style.css'
// @ts-ignore - Vite's vue-tsc setup provides the Vue component declarations at runtime.
import App from './App.vue'

createApp(App).use(ElementPlus).mount('#app')
