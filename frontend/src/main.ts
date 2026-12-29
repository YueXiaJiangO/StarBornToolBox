//Vue 程序入口
import { createApp } from 'vue'
// 引入 Element Plus UI 库 https://element-plus.org/zh-CN/guide/quickstart.html
import ElementPlus from 'element-plus' 
import 'element-plus/dist/index.css'
import './style.css'
// @ts-ignore - Vite's vue-tsc setup provides the Vue component declarations at runtime.
import App from './App.vue'

createApp(App).use(ElementPlus).mount('#app')
